import pytest
from hypothesis import given
from hypothesis import strategies as st

from latch.domain import (
    ACTIVITY_TRANSITIONS,
    RUN_TRANSITIONS,
    ValidationFailed,
    backoff_delay,
    can_transition,
    normalize_retry,
    validate_definition,
)
from latch.observability import redact
from latch.security import hash_password, new_api_key, verify_password


def test_run_terminal_states_have_no_exits_except_manual_retry():
    assert RUN_TRANSITIONS["COMPLETED"] == set()
    assert RUN_TRANSITIONS["CANCELLED"] == set()
    assert RUN_TRANSITIONS["FAILED"] == {"RUNNING"}
    assert can_transition(RUN_TRANSITIONS, "PENDING", "RUNNING")
    assert not can_transition(RUN_TRANSITIONS, "PENDING", "COMPLETED")


def test_activity_transitions():
    assert can_transition(ACTIVITY_TRANSITIONS, "READY", "RUNNING")
    assert can_transition(ACTIVITY_TRANSITIONS, "RUNNING", "DEAD_LETTER")
    assert not can_transition(ACTIVITY_TRANSITIONS, "COMPLETED", "RUNNING")
    assert not can_transition(ACTIVITY_TRANSITIONS, "PENDING", "RUNNING")


def test_backoff_grows_and_caps():
    policy = normalize_retry(
        {"initial_delay_seconds": 1, "max_delay_seconds": 10, "multiplier": 2, "jitter": 0}
    )
    assert backoff_delay(policy, 1, 0.5) == 1
    assert backoff_delay(policy, 2, 0.5) == 2
    assert backoff_delay(policy, 3, 0.5) == 4
    assert backoff_delay(policy, 10, 0.5) == 10


@given(
    attempt=st.integers(min_value=1, max_value=30),
    rand01=st.floats(min_value=0.0, max_value=0.999999),
    initial=st.floats(min_value=0.0, max_value=100.0),
    cap=st.floats(min_value=0.0, max_value=1000.0),
    jitter=st.floats(min_value=0.0, max_value=1.0),
)
def test_backoff_within_jitter_bounds(attempt, rand01, initial, cap, jitter):
    cap = max(cap, initial)
    policy = {"initial_delay_seconds": initial, "max_delay_seconds": cap, "multiplier": 2.0, "jitter": jitter}
    delay = backoff_delay(policy, attempt, rand01)
    base = min(initial * (2.0 ** (attempt - 1)), cap) if initial > 0 else 0.0
    assert delay >= 0
    assert delay <= base * (1 + jitter) + 1e-9
    assert delay >= base * (1 - jitter) - 1e-9


def _specs(activities):
    return validate_definition("wf", activities)[0]


def test_validation_rejects_cycle():
    with pytest.raises(ValidationFailed):
        _specs(
            [
                {"id": "a", "type": "echo", "depends_on": ["b"]},
                {"id": "b", "type": "echo", "depends_on": ["a"]},
            ]
        )


def test_validation_rejects_duplicates_unknown_and_self_deps():
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo"}, {"id": "a", "type": "echo"}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "depends_on": ["missing"]}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "depends_on": ["a"]}])


def test_validation_rejects_bad_limits():
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "max_attempts": 0}])
    with pytest.raises(ValidationFailed):
        _specs([{"id": "a", "type": "echo", "timeout_seconds": 99999}])


def test_password_hash_roundtrip():
    stored = hash_password("hunter2-hunter2")
    assert verify_password("hunter2-hunter2", stored)
    assert not verify_password("wrong", stored)
    assert stored != hash_password("hunter2-hunter2")  # salted


def test_api_key_hash_is_not_plaintext():
    plaintext, prefix, digest = new_api_key()
    assert plaintext.startswith("latch_")
    assert digest != plaintext and len(digest) == 64
    assert prefix in plaintext


def test_redact_strips_sensitive_keys_recursively():
    out = redact({"password": "x", "nested": [{"api_key": "y", "ok": 1}]})
    assert out["password"] == "<redacted>"
    assert out["nested"][0]["api_key"] == "<redacted>"
    assert out["nested"][0]["ok"] == 1


def test_otel_exporter_configures_when_endpoint_set(monkeypatch):
    from latch.observability import configure_tracing, get_tracer

    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:4318/v1/traces")
    assert configure_tracing("latch-test") is True
    tracer = get_tracer()
    assert tracer is not None
    with tracer.start_as_current_span("unit-smoke"):
        pass


def test_otel_noop_without_endpoint(monkeypatch):
    from latch.observability import configure_tracing

    monkeypatch.delenv("OTEL_EXPORTER_OTLP_ENDPOINT", raising=False)
    assert configure_tracing("latch-test") is False
