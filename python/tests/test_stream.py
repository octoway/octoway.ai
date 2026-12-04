import json

import pytest

from octoway import APIError, OctowayError
from octoway._sse import SSEParser

from .conftest import make, sse


def frame(o):
    return f"data: {json.dumps(o)}\n\n"


def test_yields_openai_chunks_until_done_and_asks_for_event_stream():
    c, m = make(
        [
            sse(
                [
                    frame({"id": "1", "choices": [{"index": 0, "delta": {"content": "Hel"}, "finish_reason": None}]}),
                    frame({"id": "1", "choices": [{"index": 0, "delta": {"content": "lo"}, "finish_reason": None}]}),
                    "data: [DONE]\n\n",
                ]
            )
        ]
    )
    with c.chat.completions.create(model="m", messages=[], stream=True) as stream:
        text = "".join(ch["choices"][0]["delta"].get("content") or "" for ch in stream)
    assert text == "Hello"
    assert m.calls[0].headers["accept"] == "text/event-stream"
    assert m.calls[0].body["stream"] is True


def test_parser_copes_with_split_chunks_crlf_and_comments():
    whole = (": keep-alive\r\n\r\n" + frame({"n": 1})).replace("\n", "\r\n") + frame({"n": 2}) + "data: [DONE]\n\n"
    p = SSEParser()
    events = []
    for part in (whole[:17], whole[17:40], whole[40:]):
        events += p.feed(part)
    events += p.finish()
    assert [e["data"] for e in events] == ['{"n": 1}', '{"n": 2}', "[DONE]"]


def test_parser_does_not_split_crlf_across_chunks():
    p = SSEParser()
    ev = p.feed("data: a\r") + p.feed("\n\r") + p.feed("\n")
    assert [e["data"] for e in ev] == ["a"]


def test_parser_joins_multiline_data_and_flushes_a_final_unterminated_event():
    p = SSEParser()
    assert p.feed('data: {"a":\ndata: 1}\n\n')[0]["data"] == '{"a":\n1}'
    assert p.feed("data: tail") == []
    assert p.finish()[0]["data"] == "tail"


def test_anthropic_error_event_raises_api_error():
    body = json.dumps({"type": "error", "error": {"type": "overloaded_error", "message": "busy"}})
    c, _ = make([sse([f"event: error\ndata: {body}\n\n"])])
    stream = c.messages.create(model="m", max_tokens=5, messages=[], stream=True)
    with pytest.raises(APIError, match="busy"):
        list(stream)


def test_stream_cannot_be_iterated_twice():
    c, _ = make([sse(["data: [DONE]\n\n"])])
    s = c.chat.completions.create(model="m", messages=[], stream=True)
    list(s)
    with pytest.raises(OctowayError, match="twice"):
        list(s)
