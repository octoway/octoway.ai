import { describe, expect, it } from 'vitest';
import { TaskFailedError, TaskTimeoutError } from '../src/index.js';
import { extractTaskId, normalizeResult, normalizeStatus, parseResultUrls } from '../src/core/task.js';
import { client, json } from './helpers.js';

describe('status / url normalization', () => {
  it('maps every channel vocabulary to four states', () => {
    for (const s of ['succeeded', 'success', 'SUCCESS', 'completed']) expect(normalizeStatus(s)).toBe('succeeded');
    for (const s of ['failed', 'FAILED', 'error']) expect(normalizeStatus(s)).toBe('failed');
    for (const s of ['queued', 'pending']) expect(normalizeStatus(s)).toBe('pending');
    for (const s of ['running', 'PROCESSING', 'whatever', undefined]) expect(normalizeStatus(s)).toBe('running');
  });

  it('parses single, comma-separated and JSON-array result urls without breaking query commas', () => {
    expect(parseResultUrls('https://a/x.png')).toEqual(['https://a/x.png']);
    expect(parseResultUrls('https://a/1.png,https://a/2.png')).toEqual(['https://a/1.png', 'https://a/2.png']);
    expect(parseResultUrls('["https://a/1.png","https://a/2.png"]')).toEqual(['https://a/1.png', 'https://a/2.png']);
    expect(parseResultUrls('https://a/x?sig=a,b')).toEqual(['https://a/x?sig=a,b']);
    expect(parseResultUrls(null)).toEqual([]);
  });

  it('extracts the task id from every submit shape', () => {
    expect(extractTaskId({ code: 200, data: 'abc' })).toBe('abc');
    expect(extractTaskId({ code: 200, data: { taskId: 't9' } })).toBe('t9');
    expect(extractTaskId({ id: 'v1', task_id: 'v1', status: 'PROCESSING' })).toBe('v1');
    expect(extractTaskId({ code: 200, data: null })).toBeUndefined();
  });

  it('normalizes an envelope result and a /v1/videos result', () => {
    const a = normalizeResult('1', { code: 200, msg: 'success', data: { id: '1', status: 'succeeded', resultUrl: 'https://a/v.mp4' } });
    expect(a).toMatchObject({ status: 'succeeded', resultUrl: 'https://a/v.mp4' });
    const b = normalizeResult('2', { id: '2', status: 'success', progress: 100, video_url: 'https://a/w.mp4' });
    expect(b).toMatchObject({ status: 'succeeded', resultUrl: 'https://a/w.mp4', progress: 100 });
    const f = normalizeResult('3', { id: '3', status: 'failed', error: { code: 'x', message: 'bad prompt' } });
    expect(f.error).toEqual({ code: 'x', message: 'bad prompt' });
  });
});

const submitted = json({ code: 200, msg: 'success', data: 'task-1' });
const running = json({ code: 200, data: { id: 'task-1', status: 'processing' } });
const done = json({ code: 200, data: { id: 'task-1', status: 'succeeded', resultUrl: 'https://cdn/x.mp4' } });
const failed = json({ code: 200, data: { id: 'task-1', status: 'failed', errorMsg: 'prompt_unsafe' } });

describe('Task polling', () => {
  it('submit() returns a Task; wait() polls until succeeded and reports each update', async () => {
    const { c, calls } = client([submitted, running, running, done]);
    const task = await c.video.kling.textToVideo.submit({ model: 'kling-2.6', prompt: 'a cat' });
    expect(task.id).toBe('task-1');
    const seen: string[] = [];
    const r = await task.wait({ pollInterval: 1, maxPollInterval: 2, onUpdate: (x) => seen.push(x.status) });
    expect(r.resultUrl).toBe('https://cdn/x.mp4');
    expect(seen).toEqual(['running', 'running', 'succeeded']);
    expect(calls[0].url).toBe('https://api.octoway.ai/api/octoway/generator/kling');
    expect(calls[1].url).toBe('https://api.octoway.ai/api/octoway/info/kling?id=task-1');
    expect(calls[1].method).toBe('GET');
  });

  it('run() = submit + wait', async () => {
    const { c } = client([submitted, done]);
    const r = await c.video.kling.textToVideo.run({ model: 'kling-2.6', prompt: 'a cat' }, { pollInterval: 1 });
    expect(r.status).toBe('succeeded');
  });

  it('throws TaskFailedError (with the id and reason) when the task fails', async () => {
    const { c } = client([submitted, failed]);
    const e = await c.video.kling.textToVideo.run({ model: 'kling-2.6', prompt: 'x' }, { pollInterval: 1 }).catch((x) => x);
    expect(e).toBeInstanceOf(TaskFailedError);
    expect(e.taskId).toBe('task-1');
    expect(e.message).toBe('prompt_unsafe');
  });

  it('throws TaskTimeoutError but leaves the task usable', async () => {
    const { c } = client([submitted, running]);
    const task = await c.video.kling.textToVideo.submit({ model: 'kling-2.6', prompt: 'x' });
    await expect(task.wait({ pollInterval: 1, timeout: 30 })).rejects.toBeInstanceOf(TaskTimeoutError);
    expect((await task.get()).status).toBe('running');
  });

  it('can be cancelled with an AbortSignal', async () => {
    const { c } = client([submitted, running]);
    const task = await c.video.kling.textToVideo.submit({ model: 'kling-2.6', prompt: 'x' });
    const ctl = new AbortController();
    const p = task.wait({ pollInterval: 50, signal: ctl.signal });
    setTimeout(() => ctl.abort(new Error('stop')), 10);
    await expect(p).rejects.toThrow('stop');
  });

  it('tasks.submit / tasks.get work for models without a generated method', async () => {
    const { c, calls } = client([submitted, done]);
    const t = await c.tasks.submit('brand-new-model', { prompt: 'x' });
    const r = await t.wait({ pollInterval: 1 });
    expect(r.resultUrls).toEqual(['https://cdn/x.mp4']);
    expect(calls[1].url).toBe('https://api.octoway.ai/api/octoway/info/brand-new-model?id=task-1');
  });

  it('rebuilds a Task from an id', async () => {
    const { c, calls } = client([done]);
    const r = await c.video.kling.textToVideo.task('abc/1').get();
    expect(r.status).toBe('succeeded');
    expect(calls[0].url).toBe('https://api.octoway.ai/api/octoway/info/kling?id=abc%2F1');
  });
});
