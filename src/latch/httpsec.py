"""Connection-time outbound HTTP security (anti-SSRF / DNS-rebinding).

``safe_request`` resolves the hostname ONCE via a time-bounded resolver
(daemon thread + bounded semaphore, so a wedged DNS server cannot suspend
the caller past the overall deadline or accumulate unbounded threads),
validates every resolved IP, then connects to a validated IP directly.
For HTTPS the TLS handshake uses SNI + certificate hostname verification
against the original hostname, so pinning does not weaken TLS. Redirects
are never followed (a 3xx is just a response status), response bodies are
size-bounded, and only http/https schemes on policy-allowed ports are
reachable. Private/loopback destinations require either an explicit
development opt-in or an exact entry in the per-host allowlist
(``LATCH_WEBHOOK_ALLOW_HOSTS``); metadata/link-local ranges are always
blocked.
"""

from __future__ import annotations

import contextlib
import ipaddress
import queue
import socket
import ssl
import threading
import time
from urllib.parse import urlparse

# Bounded concurrent resolutions: a stuck resolver holds one slot (daemon
# thread) until it returns; beyond the cap, new resolutions fail fast
# instead of accumulating threads. The CALLER always respects its deadline.
_RESOLVE_SEMAPHORE = threading.BoundedSemaphore(16)


def _resolve(host: str, port: int, timeout: float, getaddrinfo_fn) -> list:
    """Resolve ``host`` with a hard caller-side timeout.

    Runs getaddrinfo on a daemon thread under a bounded semaphore, so a
    wedged resolver cannot suspend the caller past ``timeout`` and cannot
    accumulate unbounded threads (stuck slots are released when the
    resolver eventually returns; the thread dies with the process).
    """
    if not _RESOLVE_SEMAPHORE.acquire(blocking=False):
        raise TimeoutError("too many concurrent DNS resolutions")
    result_q: queue.Queue = queue.Queue(maxsize=1)

    def worker() -> None:
        try:
            result_q.put(("ok", getaddrinfo_fn(host, port, proto=socket.IPPROTO_TCP)))
        except BaseException as exc:  # noqa: BLE001 - forwarded to caller
            result_q.put(("err", exc))
        finally:
            _RESOLVE_SEMAPHORE.release()

    thread = threading.Thread(target=worker, daemon=True, name="latch-dns-resolve")
    thread.start()
    try:
        kind, value = result_q.get(timeout=timeout)
    except queue.Empty:
        raise TimeoutError(f"DNS resolution timed out after {timeout:.1f}s for {host!r}") from None
    if kind == "err":
        raise value
    return value


def _ip_block_reason(ip_str: str, allow_private: bool, host_allowed: bool = False) -> str | None:
    try:
        ip = ipaddress.ip_address(ip_str)
    except ValueError:
        return f"unparsable address {ip_str!r}"
    # IPv4-mapped IPv6 must be judged by the embedded IPv4 address.
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    if ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified:
        return f"{ip} is a blocked range (link-local/reserved/multicast)"
    # Private/loopback require general opt-in (dev) OR an exact allowlist
    # entry for this destination (precise internal destinations only).
    if not allow_private and not host_allowed and (ip.is_private or ip.is_loopback):
        return f"{ip} is private/loopback"
    return None


def _host_allowed(host: str, ip_str: str | None, allow_hosts: frozenset[str]) -> bool:
    return host in allow_hosts or (ip_str is not None and ip_str in allow_hosts)


def url_block_reason(
    url: str,
    *,
    allow_private: bool = False,
    allow_hosts: frozenset[str] = frozenset(),
    resolve_timeout: float = 3.0,
) -> str | None:
    """Pre-flight check used at configuration time (fast feedback).

    The authoritative enforcement is at connection time in ``safe_request``;
    this helper exists so bad targets are rejected when configured.
    Resolution is time-bounded (see ``_resolve``).
    """
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return f"scheme {parsed.scheme!r} not allowed"
    host = parsed.hostname
    if not host:
        return "missing host"
    if host in {"metadata.google.internal", "metadata"}:
        return "cloud metadata host"
    host_allowed = _host_allowed(host, None, allow_hosts)
    port = _effective_port(parsed, allow_private=allow_private or host_allowed)
    if isinstance(port, str):
        return port
    try:
        infos = _resolve(host, port, resolve_timeout, socket.getaddrinfo)
    except TimeoutError as exc:
        return str(exc)
    except socket.gaierror as exc:
        return f"cannot resolve host: {exc}"
    for info in infos:
        ip_str = info[4][0]
        reason = _ip_block_reason(ip_str, allow_private, _host_allowed(host, ip_str, allow_hosts))
        if reason:
            return reason
    return None


def _effective_port(parsed, *, allow_private: bool) -> int | str:
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        return f"scheme {parsed.scheme!r} not allowed"
    try:
        port = parsed.port
    except ValueError:
        return "invalid port"
    if port is None:
        return 443 if scheme == "https" else 80
    if not allow_private and port not in (80, 443):
        return f"port {port} not allowed (only 80/443 unless private targets are allowed)"
    return port


class SafeResponse:
    def __init__(self, status: int, body: bytes):
        self.status = status
        self.body = body


def safe_request(
    method: str,
    url: str,
    *,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 5.0,
    allow_private: bool = False,
    ssl_context: ssl.SSLContext | None = None,
    max_response_bytes: int = 65_536,
    max_header_bytes: int = 65_536,
    deadline_seconds: float = 30.0,
    allow_hosts: frozenset[str] = frozenset(),
    _getaddrinfo=socket.getaddrinfo,
) -> SafeResponse:
    """Send one HTTP request to a validated, pinned destination IP.

    A single monotonic deadline covers DNS, connect, TLS, write, and read;
    ``timeout`` bounds each individual blocking operation within it.
    Redirects are never followed. Response bodies are truncated at
    ``max_response_bytes`` and header blocks larger than
    ``max_header_bytes`` are rejected.

    Raises ValueError when the destination is blocked by policy; raises
    OSError/ssl errors on connection failures.
    """
    deadline = time.monotonic() + deadline_seconds
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        raise ValueError(f"scheme {parsed.scheme!r} not allowed")
    host = parsed.hostname
    if not host:
        raise ValueError("missing host")
    if host in {"metadata.google.internal", "metadata"}:
        raise ValueError("cloud metadata host blocked")
    host_allowed_early = _host_allowed(host, None, allow_hosts)
    port_or_err = _effective_port(parsed, allow_private=allow_private or host_allowed_early)
    if isinstance(port_or_err, str):
        raise ValueError(port_or_err)
    port = port_or_err

    # Resolve ONCE (time-bounded, on a daemon thread so a wedged resolver
    # cannot suspend the caller past the deadline) and validate every
    # candidate; connect to a validated IP.
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("outbound request deadline exceeded before DNS resolution")
    infos = _resolve(host, port, remaining, _getaddrinfo)
    candidates: list[str] = []
    for info in infos:
        ip_str = info[4][0]
        reason = _ip_block_reason(ip_str, allow_private, _host_allowed(host, ip_str, allow_hosts))
        if reason:
            raise ValueError(f"destination blocked: {reason}")
        candidates.append(ip_str)
    if not candidates:
        raise ValueError("no addresses resolved")

    path = parsed.path or "/"
    if parsed.query:
        path += f"?{parsed.query}"
    request_headers = {"Host": host if port in (80, 443) else f"{host}:{port}", "Connection": "close"}
    if headers:
        request_headers.update(headers)
    if body is not None:
        request_headers.setdefault("Content-Length", str(len(body)))
    head = "\r\n".join(
        [f"{method.upper()} {path} HTTP/1.1", *[f"{k}: {v}" for k, v in request_headers.items()], "", ""]
    )
    payload = head.encode() + (body or b"")

    def _remaining() -> float:
        left = deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("outbound request deadline exceeded")
        return min(timeout, left)

    last_exc: Exception | None = None
    for ip_str in candidates:
        family = socket.AF_INET6 if ":" in ip_str else socket.AF_INET
        raw_sock = socket.socket(family, socket.SOCK_STREAM)
        raw_sock.settimeout(_remaining())
        try:
            raw_sock.connect((ip_str, port))
            sock: socket.socket = raw_sock
            if scheme == "https":
                context = ssl_context or ssl.create_default_context()
                raw_sock.settimeout(_remaining())
                sock = context.wrap_socket(raw_sock, server_hostname=host)
            sock.settimeout(_remaining())
            sock.sendall(payload)
            response_bytes = b""
            header_end = -1
            while len(response_bytes) <= max_response_bytes + max_header_bytes:
                if time.monotonic() >= deadline:
                    raise TimeoutError("outbound request deadline exceeded during body read")
                sock.settimeout(_remaining())
                chunk = sock.recv(8192)
                if not chunk:
                    break
                response_bytes += chunk
                if header_end < 0:
                    header_end = response_bytes.find(b"\r\n\r\n")
                    if header_end > max_header_bytes:
                        raise ValueError("response headers exceed size bound")
            sock.close()
            if header_end < 0 and b"\r\n\r\n" not in response_bytes:
                raise ValueError("response headers exceed size bound or missing")
            status_line = response_bytes.split(b"\r\n", 1)[0].decode("latin-1", "replace")
            parts = status_line.split()
            status = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
            header_end = response_bytes.find(b"\r\n\r\n")
            resp_body = response_bytes[header_end + 4 :] if header_end >= 0 else b""
            return SafeResponse(status=status, body=resp_body[:max_response_bytes])
        except Exception as exc:  # try the next validated address
            last_exc = exc
            with contextlib.suppress(Exception):
                raw_sock.close()
    raise OSError(f"all validated addresses failed: {last_exc}")
