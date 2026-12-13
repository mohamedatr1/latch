"""Outbound connector security: DNS-rebinding resistance, SSRF guards, pinned TLS."""

from __future__ import annotations

import socket
import ssl
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from latch.httpsec import safe_request, url_block_reason


def _serve(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def test_metadata_and_link_local_always_blocked():
    assert url_block_reason("http://169.254.169.254/latest/meta-data", allow_private=True) is not None
    assert url_block_reason("http://metadata.google.internal/", allow_private=True) is not None
    assert url_block_reason("http://[fe80::1]/", allow_private=True) is not None
    assert url_block_reason("http://[::ffff:169.254.169.254]/", allow_private=True) is not None


def test_private_blocked_unless_allowed_and_ports_restricted():
    assert url_block_reason("http://127.0.0.1:9000/hook", allow_private=False) is not None
    assert url_block_reason("http://10.0.0.5/hook", allow_private=False) is not None
    assert url_block_reason("ftp://example.com/file", allow_private=True) is not None
    # Public IP literal: allowed by policy check (no DNS needed for literals).
    assert url_block_reason("http://93.184.216.34/hook", allow_private=False) is None


def test_safe_request_resolves_once_and_connects_to_validated_ip():
    received = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            received["body"] = self.rfile.read(length)
            received["host"] = self.headers.get("Host")
            payload = b"{}"
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = _serve(Handler)
    port = server.server_address[1]
    calls = {"n": 0}
    real_gai = socket.getaddrinfo

    def counting_gai(host, port_, *args, **kwargs):
        calls["n"] += 1
        # Classic rebinding flip: first answer is loopback, later answers
        # would be a metadata IP. A safe connector must resolve only once.
        if calls["n"] == 1:
            return real_gai("127.0.0.1", port_, *args, **kwargs)
        return real_gai("169.254.169.254", port_, *args, **kwargs)

    try:
        resp = safe_request(
            "POST",
            f"http://rebind.test:{port}/hook",
            body=b"hello",
            headers={"Content-Type": "text/plain"},
            timeout=5,
            allow_private=True,
            _getaddrinfo=counting_gai,
        )
        assert resp.status == 200
        assert calls["n"] == 1  # exactly one resolution: no TOCTOU window
        assert received["body"] == b"hello"
        assert received["host"] == f"rebind.test:{port}"
    finally:
        server.shutdown()


def test_safe_request_enforces_overall_deadline_on_slow_body():
    import time

    class SlowHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            try:
                for _ in range(10):
                    self.wfile.write(b"x" * 1024)
                    self.wfile.flush()
                    time.sleep(0.6)
            except (BrokenPipeError, ConnectionResetError):
                pass

    server = _serve(SlowHandler)
    port = server.server_address[1]
    try:
        start = time.monotonic()
        with pytest.raises((TimeoutError, OSError)):
            safe_request(
                "GET",
                f"http://127.0.0.1:{port}/slow",
                timeout=5,
                deadline_seconds=1.2,
                allow_private=True,
            )
        assert time.monotonic() - start < 3.0  # deadline held, not the 6s trickle
    finally:
        server.shutdown()


def test_safe_request_bounds_response_body():
    class BigHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            payload = b"x" * 300_000
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = _serve(BigHandler)
    port = server.server_address[1]
    try:
        resp = safe_request("GET", f"http://127.0.0.1:{port}/big", timeout=10, allow_private=True)
        assert resp.status == 200
        assert len(resp.body) <= 65_536
    finally:
        server.shutdown()


def test_safe_request_rejects_oversized_headers():
    class BigHeaderHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(200)
            self.send_header("X-Pad", "a" * 80_000)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"ok")

    server = _serve(BigHeaderHandler)
    port = server.server_address[1]
    try:
        with pytest.raises((ValueError, OSError)):
            safe_request("GET", f"http://127.0.0.1:{port}/h", timeout=10, allow_private=True)
    finally:
        server.shutdown()


def test_dns_resolution_timeout_bounds_caller():
    """A wedged resolver cannot suspend the caller past the deadline."""
    import time

    def stuck_gai(host, port, *args, **kwargs):
        time.sleep(5)
        return socket.getaddrinfo("127.0.0.1", port, *args, **kwargs)

    start = time.monotonic()
    with pytest.raises(TimeoutError):
        safe_request(
            "GET",
            "http://slow-dns.example/hook",
            timeout=5,
            deadline_seconds=0.6,
            allow_private=True,
            _getaddrinfo=stuck_gai,
        )
    assert time.monotonic() - start < 2.5


def test_allowlist_permits_only_listed_private_hosts():
    # Exact allowlist entry (by IP literal) permits a loopback destination.
    assert url_block_reason("http://127.0.0.1:9000/hook", allow_hosts=frozenset({"127.0.0.1"})) is None
    # A different loopback destination without an entry stays blocked.
    assert url_block_reason("http://127.0.0.1:9000/hook") is not None
    # Hostname allowlist entry permits its private resolution; the port
    # restriction is lifted only for allowlisted hosts.
    assert (
        url_block_reason(
            "http://10.0.0.5:8080/hook", allow_private=False, allow_hosts=frozenset({"10.0.0.5"})
        )
        is None
    )
    # Metadata/link-local stay blocked even when allowlisted by IP.
    assert (
        url_block_reason(
            "http://169.254.169.254/latest", allow_private=True, allow_hosts=frozenset({"169.254.169.254"})
        )
        is not None
    )


def test_safe_request_never_follows_redirects():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_response(302)
            self.send_header("Location", "http://169.254.169.254/latest/meta-data")
            self.send_header("Content-Length", "0")
            self.end_headers()

    server = _serve(Handler)
    port = server.server_address[1]
    try:
        resp = safe_request("GET", f"http://127.0.0.1:{port}/redir", timeout=5, allow_private=True)
        assert resp.status == 302  # returned as-is, not followed to metadata IP
    finally:
        server.shutdown()


def test_safe_request_blocks_metadata_without_connecting():
    with pytest.raises(ValueError):
        safe_request("GET", "http://169.254.169.254/latest/meta-data", timeout=2, allow_private=True)


def _make_tls_server():
    """Local HTTPS server with a CA-signed cert for 'localhost'."""
    import datetime as _dt

    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import NameOID

    ca_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    ca_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Test CA")])
    ca_cert = (
        x509.CertificateBuilder()
        .subject_name(ca_name)
        .issuer_name(ca_name)
        .public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(_dt.datetime.now(_dt.UTC) - _dt.timedelta(days=1))
        .not_valid_after(_dt.datetime.now(_dt.UTC) + _dt.timedelta(days=30))
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .add_extension(
            x509.KeyUsage(
                digital_signature=False,
                content_commitment=False,
                key_encipherment=False,
                data_encipherment=False,
                key_agreement=False,
                key_cert_sign=True,
                crl_sign=False,
                encipher_only=False,
                decipher_only=False,
            ),
            critical=True,
        )
        .sign(ca_key, hashes.SHA256())
    )
    leaf_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    leaf_cert = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "localhost")]))
        .issuer_name(ca_name)
        .public_key(leaf_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(_dt.datetime.now(_dt.UTC) - _dt.timedelta(days=1))
        .not_valid_after(_dt.datetime.now(_dt.UTC) + _dt.timedelta(days=30))
        .add_extension(x509.SubjectAlternativeName([x509.DNSName("localhost")]), critical=False)
        .sign(ca_key, hashes.SHA256())
    )

    import tempfile
    from pathlib import Path

    tmp = Path(tempfile.mkdtemp())
    cert_path = tmp / "leaf.pem"
    key_path = tmp / "leaf-key.pem"
    ca_path = tmp / "ca.pem"
    cert_path.write_bytes(leaf_cert.public_bytes(serialization.Encoding.PEM))
    key_path.write_bytes(
        leaf_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    ca_path.write_bytes(ca_cert.public_bytes(serialization.Encoding.PEM))

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            payload = b"secure-ok"
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(str(cert_path), str(key_path))
    server.socket = ctx.wrap_socket(server.socket, server_side=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    client_ctx = ssl.create_default_context(cafile=str(ca_path))
    return server, client_ctx


def test_safe_request_pinned_ip_preserves_tls_hostname_verification():
    server, client_ctx = _make_tls_server()
    port = server.server_address[1]
    try:
        seen_hosts = []

        def gai(host, p, *a, **kw):
            seen_hosts.append(host)
            return socket.getaddrinfo("127.0.0.1", p, *a, **kw)

        resp = safe_request(
            "GET",
            f"https://localhost:{port}/secure",
            timeout=5,
            allow_private=True,
            ssl_context=client_ctx,
            _getaddrinfo=gai,
        )
        assert resp.status == 200
        assert resp.body == b"secure-ok"
        assert seen_hosts == ["localhost"]  # SNI/verification used the hostname, not the IP
    finally:
        server.shutdown()
