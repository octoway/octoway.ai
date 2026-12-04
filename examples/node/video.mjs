// Generate a video and wait for it. Run: OCTOWAY_API_KEY=sk-... node video.mjs
import { InsufficientCreditsError, Octoway, TaskFailedError } from 'octoway';

const client = new Octoway();

try {
  const task = await client.video.kling.textToVideo.submit({
    model: 'kling-2.6',
    prompt: 'A paper boat drifting down a rainy street, cinematic',
  });
  console.log(`submitted ${task.id}`);

  const result = await task.wait({ onUpdate: (r) => console.log(r.status, r.progress ?? '') });
  console.log(result.resultUrl);
} catch (e) {
  if (e instanceof InsufficientCreditsError) console.error('Not enough credits: top up and try again.');
  else if (e instanceof TaskFailedError) console.error(`Task ${e.taskId} failed (refunded): ${e.message}`);
  else throw e;
}
