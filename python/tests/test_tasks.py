import pytest

from octoway import TaskFailedError, TaskTimeoutError
from octoway._task import extract_task_id, normalize_result, normalize_status, parse_result_urls

from .conftest import jr, make

SUBMITTED = jr({"code": 200, "msg": "success", "data": "task-1"})
RUNNING = jr({"code": 200, "data": {"id": "task-1", "status": "processing"}})
DONE = jr({"code": 200, "data": {"id": "task-1", "status": "succeeded", "resultUrl": "https://cdn/x.mp4"}})
FAILED = jr({"code": 200, "data": {"id": "task-1", "status": "failed", "errorMsg": "prompt_unsafe"}})


def test_status_vocabularies_map_to_four_states():
    for s in ("succeeded", "success", "SUCCESS", "completed"):
        assert normalize_status(s) == "succeeded"
    for s in ("failed", "FAILED", "error"):
        assert normalize_status(s) == "failed"
    for s in ("queued", "pending"):
        assert normalize_status(s) == "pending"
    for s in ("running", "PROCESSING", "whatever", None):
        assert normalize_status(s) == "running"


def test_result_urls_single_comma_json_and_query_commas():
    assert parse_result_urls("https://a/x.png") == ["https://a/x.png"]
    assert parse_result_urls("https://a/1.png,https://a/2.png") == ["https://a/1.png", "https://a/2.png"]
    assert parse_result_urls('["https://a/1.png","https://a/2.png"]') == ["https://a/1.png", "https://a/2.png"]
    assert parse_result_urls("https://a/x?sig=a,b") == ["https://a/x?sig=a,b"]
    assert parse_result_urls(None) == []


def test_task_id_from_every_submit_shape():
    assert extract_task_id({"code": 200, "data": "abc"}) == "abc"
    assert extract_task_id({"code": 200, "data": {"taskId": "t9"}}) == "t9"
    assert extract_task_id({"id": "v1", "task_id": "v1", "status": "PROCESSING"}) == "v1"
    assert extract_task_id({"code": 200, "data": None}) is None


def test_normalizes_envelope_and_flat_results():
    a = normalize_result("1", {"code": 200, "msg": "success", "data": {"id": "1", "status": "succeeded", "resultUrl": "https://a/v.mp4"}})
    assert (a.status, a.result_url) == ("succeeded", "https://a/v.mp4")
    b = normalize_result("2", {"id": "2", "status": "success", "progress": 100, "video_url": "https://a/w.mp4"})
    assert (b.status, b.result_url, b.progress) == ("succeeded", "https://a/w.mp4", 100)
    f = normalize_result("3", {"id": "3", "status": "failed", "error": {"code": "x", "message": "bad prompt"}})
    assert f.error == {"code": "x", "message": "bad prompt"}


def test_a_failed_envelope_does_not_report_success_as_the_reason():
    f = normalize_result("3", {"code": 200, "msg": "success", "data": {"status": "failed"}})
    assert f.error["message"] == "Task failed"


def test_submit_returns_a_task_and_wait_polls_to_success():
    c, m = make([SUBMITTED, RUNNING, RUNNING, DONE])
    task = c.video.kling.text_to_video.submit(model="kling-2.6", prompt="a cat")
    assert task.id == "task-1"
    seen = []
    r = task.wait(poll_interval=0.001, on_update=lambda x: seen.append(x.status))
    assert r.result_url == "https://cdn/x.mp4" and seen == ["running", "running", "succeeded"]
    assert m.calls[0].url == "https://api.octoway.ai/api/octoway/generator/kling"
    assert m.calls[1].url == "https://api.octoway.ai/api/octoway/info/kling?id=task-1" and m.calls[1].method == "GET"


def test_run_is_submit_plus_wait():
    c, _ = make([SUBMITTED, DONE])
    assert c.video.kling.text_to_video.run(model="kling-2.6", prompt="a cat", poll_interval=0.001).status == "succeeded"


def test_failed_task_raises_with_id_and_reason():
    c, _ = make([SUBMITTED, FAILED])
    with pytest.raises(TaskFailedError) as ei:
        c.video.kling.text_to_video.run(model="kling-2.6", prompt="x", poll_interval=0.001)
    assert ei.value.task_id == "task-1" and str(ei.value) == "prompt_unsafe"


def test_timeout_raises_but_the_task_stays_usable():
    c, _ = make([SUBMITTED, RUNNING])
    task = c.video.kling.text_to_video.submit(model="kling-2.6", prompt="x")
    with pytest.raises(TaskTimeoutError):
        task.wait(poll_interval=0.001, timeout=0)
    assert task.get().status == "running"


def test_generic_task_api_for_models_without_a_generated_method():
    c, m = make([SUBMITTED, DONE])
    t = c.tasks.submit("brand-new-model", {"prompt": "x"})
    assert t.wait(poll_interval=0.001).result_urls == ["https://cdn/x.mp4"]
    assert m.calls[1].url == "https://api.octoway.ai/api/octoway/info/brand-new-model?id=task-1"


def test_rebuild_a_task_from_an_id():
    c, m = make([DONE])
    assert c.video.kling.text_to_video.task("abc/1").get().status == "succeeded"
    assert m.calls[0].url == "https://api.octoway.ai/api/octoway/info/kling?id=abc%2F1"
