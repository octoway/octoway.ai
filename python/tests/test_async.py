import asyncio
import json

import pytest

from octoway import APIError, AuthenticationError, InternalServerError, TaskFailedError

from .conftest import err, jr, make_async, sse

SUBMITTED = jr({"code": 200, "data": "task-1"})
RUNNING = jr({"code": 200, "data": {"id": "task-1", "status": "processing"}})
DONE = jr({"code": 200, "data": {"id": "task-1", "status": "succeeded", "resultUrl": "https://cdn/x.mp4"}})
FAILED = jr({"code": 200, "data": {"id": "task-1", "status": "failed", "errorMsg": "prompt_unsafe"}})


def run(coro):
    return asyncio.run(coro)


def test_async_run_polls_and_returns_the_result():
    async def go():
        c, m = make_async([SUBMITTED, RUNNING, DONE])
        async with c:
            r = await c.video.kling.text_to_video.run(model="kling-2.6", prompt="x", poll_interval=0.001)
        return r, m

    r, m = run(go())
    assert r.result_url == "https://cdn/x.mp4" and len(m.calls) == 3


def test_async_failed_task_raises():
    async def go():
        c, _ = make_async([SUBMITTED, FAILED])
        await c.video.kling.text_to_video.run(model="kling-2.6", prompt="x", poll_interval=0.001)

    with pytest.raises(TaskFailedError):
        run(go())


def test_async_error_mapping_and_envelope():
    async def go(reply):
        c, _ = make_async([reply])
        await c.models.list()

    with pytest.raises(AuthenticationError):
        run(go(err(401, "invalid_api_key")))

    async def env():
        c, _ = make_async([jr({"code": 500, "msg": "no longer supported", "data": None})])
        await c.tasks.submit("kling", {})

    with pytest.raises(InternalServerError):
        run(env())


def test_async_post_is_not_retried_on_5xx_but_429_is(no_sleep):
    async def go():
        c, m = make_async([err(502, "x", "server_error")])
        try:
            await c.tasks.submit("kling", {})
        except InternalServerError:
            pass
        c2, m2 = make_async([jr({"error": {"message": "slow"}}, 429), jr({"code": 200, "data": "t"})])
        await c2.tasks.submit("kling", {})
        return len(m.calls), len(m2.calls)

    assert run(go()) == (1, 2)


def test_async_streaming_and_stream_error():
    async def go():
        ok = sse([f"data: {json.dumps({'choices': [{'delta': {'content': 'Hi'}}]})}\n\n", "data: [DONE]\n\n"])
        c, _ = make_async([ok])
        out = []
        stream = await c.chat.completions.create(model="m", messages=[], stream=True)
        async for ch in stream:
            out.append(ch["choices"][0]["delta"]["content"])
        bad = sse(['event: error\ndata: {"error":{"message":"busy"}}\n\n'])
        c2, _ = make_async([bad])
        s2 = await c2.messages.create(model="m", max_tokens=5, messages=[], stream=True)
        try:
            async for _ in s2:
                pass
        except APIError as e:
            return out, str(e)

    assert run(go()) == (["Hi"], "busy")


def test_async_multipart_and_path_vars():
    async def go():
        c, m = make_async([jr({"created": 1, "data": []}), jr({"candidates": []})])
        await c.image.gpt_image.sync_call_edits.run(model="gpt-image-2", prompt="p", image=[b"abc"])
        await c.image.nano.sync_call.run(model="gemini-2.5-flash-image", contents=[], generationConfig={})
        return m

    m = run(go())
    assert b'name="image[]"' in m.calls[0].raw
    assert m.calls[1].url.endswith("/v1beta/models/gemini-2.5-flash-image:generateContent")
