"""Generate a video and wait for it. Run: OCTOWAY_API_KEY=sk-... python video.py"""
from octoway import InsufficientCreditsError, Octoway, TaskFailedError

client = Octoway()

try:
    task = client.video.kling.text_to_video.submit(
        model="kling-2.6",
        prompt="A paper boat drifting down a rainy street, cinematic",
    )
    print("submitted", task.id)

    result = task.wait(on_update=lambda r: print(r.status, r.progress if r.progress is not None else ""))
    print(result.result_url)
except InsufficientCreditsError:
    print("Not enough credits: top up and try again.")
except TaskFailedError as e:
    print(f"Task {e.task_id} failed (refunded): {e}")
