import re
from pathlib import Path

import httpx
import pytest

import octoway
from octoway import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    InsufficientCreditsError,
    InternalServerError,
    ModelOfflineError,
    NotFoundError,
    Octoway,
    OctowayError,
    PermissionDeniedError,
    RateLimitError,
)

from .conftest import err, jr, make


def test_version_matches_pyproject():
    text = (Path(__file__).parent.parent / "pyproject.toml").read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
    assert m and octoway.__version__ == m.group(1)


def test_sends_bearer_auth_json_body_and_user_agent():
    c, m = make([jr({"id": "x", "choices": []})])
    c.chat.completions.create(model="m", messages=[{"role": "user", "content": "hi"}])
    call = m.calls[0]
    assert call.url == "https://api.octoway.ai/v1/chat/completions"
    assert call.headers["authorization"] == "Bearer sk-test"
    assert call.headers["content-type"] == "application/json"
    assert re.match(r"octoway-python/", call.headers["user-agent"])
    assert call.body["model"] == "m"


def test_base_url_ignores_trailing_v1_and_slash():
    c, m = make([jr({"data": []})], base_url="https://gw.example.com/v1/")
    c.models.list()
    assert m.calls[0].url == "https://gw.example.com/v1/models"


def test_models_list_needs_no_key_and_sends_none(monkeypatch):
    monkeypatch.delenv("OCTOWAY_API_KEY", raising=False)
    from .conftest import Mock

    m = Mock([jr({"object": "list", "data": []})])
    c = Octoway(http_client=httpx.Client(transport=httpx.MockTransport(m.handler)))
    c.models.list()
    assert "authorization" not in m.calls[0].headers


def test_missing_key_fails_before_any_request(monkeypatch):
    monkeypatch.delenv("OCTOWAY_API_KEY", raising=False)
    from .conftest import Mock

    m = Mock([jr({})])
    c = Octoway(http_client=httpx.Client(transport=httpx.MockTransport(m.handler)))
    with pytest.raises(OctowayError, match="Missing API key"):
        c.chat.completions.create(model="m", messages=[])
    assert m.calls == []


def test_model_ids_with_slashes_keep_them():
    c, m = make([jr({"id": "anthropic/claude-x"})])
    c.models.retrieve("anthropic/claude-x")
    assert m.calls[0].url == "https://api.octoway.ai/v1/models/anthropic/claude-x"


@pytest.mark.parametrize(
    "status,code,cls",
    [
        (400, "invalid_request", BadRequestError),
        (401, "invalid_api_key", AuthenticationError),
        (402, "insufficient_quota", InsufficientCreditsError),
        (403, "model_not_allowed", PermissionDeniedError),
        (404, "model_not_found", NotFoundError),
    ],
)
def test_error_mapping_and_no_retry_on_4xx(status, code, cls):
    c, m = make([err(status, code)])
    with pytest.raises(cls) as ei:
        c.models.list()
    e = ei.value
    assert (e.status, e.code, str(e)) == (status, code, f"msg {code}")
    assert len(m.calls) == 1


def test_model_offline_is_typed_and_never_retried():
    c, m = make([err(503, "model_temporarily_offline", "server_error")])
    with pytest.raises(ModelOfflineError):
        c.models.list()
    assert len(m.calls) == 1


def test_envelope_failure_on_http_200_becomes_an_api_error():
    c, _ = make([jr({"code": 500, "msg": "model no longer supported", "data": None})])
    with pytest.raises(InternalServerError) as ei:
        c.tasks.submit("kling", {"prompt": "x"})
    assert ei.value.status == 500 and str(ei.value) == "model no longer supported"


def test_cloudflare_problem_body_gives_a_readable_message():
    c, _ = make(
        [jr({"title": "Error 502: Bad gateway", "detail": "The origin returned an invalid response."}, 502)],
        max_retries=0,
    )
    with pytest.raises(InternalServerError, match="Error 502: Bad gateway: The origin returned"):
        c.models.list()


def test_retries_429_on_post_and_honors_retry_after(no_sleep):
    c, m = make([jr({"error": {"message": "slow"}}, 429, {"retry-after": "1"}), jr({"id": "ok", "choices": []})])
    assert c.chat.completions.create(model="m", messages=[])["id"] == "ok"
    assert len(m.calls) == 2 and no_sleep == [1.0]


def test_gives_up_after_max_retries_with_retry_after():
    c, m = make([jr({"error": {"message": "x"}}, 429, {"retry-after": "2"})], max_retries=1)
    with pytest.raises(RateLimitError) as ei:
        c.chat.completions.create(model="m", messages=[])
    assert ei.value.retry_after == 2.0 and len(m.calls) == 2


def test_post_is_not_retried_on_5xx_because_the_work_may_exist():
    c, m = make([err(502, "bad_gateway", "server_error"), jr({"code": 200, "data": "t1"})])
    with pytest.raises(InternalServerError):
        c.tasks.submit("kling", {"prompt": "x"})
    assert len(m.calls) == 1


def test_get_is_retried_on_5xx():
    c, m = make([err(500, "boom", "server_error"), jr({"object": "list", "data": []})])
    assert c.models.list()["object"] == "list"
    assert len(m.calls) == 2


def test_post_is_not_retried_after_a_connection_error():
    n = {"i": 0}

    def boom(call):
        n["i"] += 1
        raise httpx.ConnectError("refused")

    c, _ = make([boom])
    with pytest.raises(APIConnectionError):
        c.tasks.submit("kling", {})
    assert n["i"] == 1


def test_timeout_becomes_api_timeout_error():
    def slow(call):
        raise httpx.ReadTimeout("slow")

    c, _ = make([slow], max_retries=0)
    with pytest.raises(APITimeoutError):
        c.tasks.get("kling", "id")


def test_per_call_request_options_override():
    c, m = make([err(500, "x", "server_error")])
    with pytest.raises(InternalServerError):
        c.models.list(request_options={"max_retries": 0})
    assert len(m.calls) == 1
