import io

import pytest

from octoway import OctowayError

from .conftest import jr, make


def test_suno_task_is_injected_from_the_descriptor():
    c, m = make([jr({"code": 200, "data": "suno-1"})])
    t = c.music.suno.create.submit(model="v6", prompt="lofi")
    assert t.id == "suno-1"
    assert m.calls[0].url == "https://api.octoway.ai/api/octoway/generator/suno"
    assert m.calls[0].body["task"] == "create"


def test_ffmpeg_uses_its_own_endpoint_and_shared_info_query():
    c, m = make(
        [
            jr({"code": 200, "data": "f1"}),
            jr({"code": 200, "data": {"taskId": "f1", "status": "succeeded", "resultUrl": "https://cdn/o.mp4"}}),
        ]
    )
    r = c.ffmpeg.compress.run(inputUrl="https://cdn/i.mp4", poll_interval=0.001)
    assert r.result_url == "https://cdn/o.mp4"
    assert m.calls[0].url == "https://api.octoway.ai/v1/ffmpeg/compress"
    assert m.calls[1].url == "https://api.octoway.ai/v1/ffmpeg/info?id=f1"


def test_gpt_image_sync_returns_the_body_directly_without_polling():
    c, m = make([jr({"created": 1, "data": [{"url": "https://cdn/i.png"}]})])
    r = c.image.gpt_image.sync_call.run(prompt="a fox", model="gpt-image-2")
    assert r["data"][0]["url"] == "https://cdn/i.png"
    assert m.calls[0].url == "https://api.octoway.ai/v1/images/generations" and len(m.calls) == 1


def test_multipart_sends_repeated_image_fields_from_bytes_paths_and_files(tmp_path):
    p = tmp_path / "from_disk.png"
    p.write_bytes(b"PNGDATA")
    c, m = make([jr({"created": 1, "data": []})])
    c.image.gpt_image.sync_call_edits.run(
        model="gpt-image-2",
        prompt="add a hat",
        image=[b"raw-bytes", ("named.png", b"x"), str(p), io.BytesIO(b"filelike")],
    )
    call = m.calls[0]
    assert call.url == "https://api.octoway.ai/v1/images/edits"
    assert call.headers["content-type"].startswith("multipart/form-data; boundary=")
    body = call.raw
    assert body.count(b'name="image[]"') == 4
    assert b'name="prompt"' in body and b"add a hat" in body
    assert b'filename="named.png"' in body and b'filename="from_disk.png"' in body
    assert b"PNGDATA" in body and b"filelike" in body


def test_path_variables_go_into_the_url_and_out_of_the_body():
    c, m = make([jr({"candidates": []})])
    c.image.nano.sync_call.run(
        model="gemini-2.5-flash-image",
        contents=[{"role": "user", "parts": [{"text": "hi"}]}],
        generationConfig={"candidateCount": 1},
    )
    assert m.calls[0].url == "https://api.octoway.ai/v1beta/models/gemini-2.5-flash-image:generateContent"
    assert "model" not in m.calls[0].body and len(m.calls[0].body["contents"]) == 1


def test_missing_path_variable_fails_before_any_request():
    c, m = make([jr({})])
    with pytest.raises(OctowayError, match='missing required parameter "model"'):
        c.image.nano.sync_call.run(model="", contents=[], generationConfig={})
    assert m.calls == []


def test_raw_async_videos_read_task_id_from_the_top_level():
    c, m = make(
        [
            jr({"id": "v1", "task_id": "v1", "status": "PROCESSING", "progress": 0}),
            jr({"id": "v1", "status": "success", "progress": 100, "video_url": "https://cdn/v.mp4"}),
        ]
    )
    r = c.video.minimax.text_to_video.run(model="minimax-h3", prompt="x", poll_interval=0.001)
    assert r.result_url == "https://cdn/v.mp4"
    assert m.calls[0].url == "https://api.octoway.ai/v1/videos" and m.calls[1].url == "https://api.octoway.ai/v1/videos/v1"


def test_none_means_not_given_and_extra_fields_pass_through():
    c, m = make([jr({"code": 200, "data": "t"})])
    c.video.kling.text_to_video.submit(model="kling-2.6", prompt="x", duration=None, some_new_field=1)
    body = m.calls[0].body
    assert "duration" not in body and body["some_new_field"] == 1


def test_every_capability_has_a_descriptor_and_declared_path_vars():
    import re

    c, _ = make([jr({})])
    seen = []

    def walk(n):
        for v in list(vars(n).values()):
            if hasattr(v, "D"):
                d = v.D
                seen.append(d.id)
                assert set(re.findall(r"\{(\w+)\}", d.path)) <= set(d.path_vars) | set()
            elif hasattr(v, "__dict__") and not isinstance(v, (str, int)):
                walk(v)

    for k in ("image", "video", "music", "asr", "ffmpeg", "tts"):
        walk(getattr(c, k))
    assert len(seen) >= 100 and len(set(seen)) == len(seen)


def test_fixed_task_value_is_not_part_of_the_public_signature():
    import inspect

    from octoway._generated import SunoCreate

    assert "task" not in inspect.signature(SunoCreate.submit).parameters
    assert "task" not in inspect.signature(SunoCreate.run).parameters
