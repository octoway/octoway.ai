import { describe, expect, it } from 'vitest';
import { client, json } from './helpers.js';

describe('generated capabilities against the real spec', () => {
  it('Suno: the task field is injected from the descriptor and the shared endpoint is used', async () => {
    const { c, calls } = client([json({ code: 200, data: 'suno-1' })]);
    const t = await c.music.suno.create.submit({ prompt: 'lofi' } as any);
    expect(t.id).toBe('suno-1');
    expect(calls[0].url).toBe('https://api.octoway.ai/api/octoway/generator/suno');
    expect(calls[0].body.task).toBe('create');
  });

  it('FFmpeg: operation endpoint + shared /v1/ffmpeg/info query', async () => {
    const { c, calls } = client([
      json({ code: 200, data: 'f1' }),
      json({ code: 200, data: { taskId: 'f1', status: 'succeeded', resultUrl: 'https://cdn/o.mp4' } }),
    ]);
    const r = await c.ffmpeg.compress.run({ inputUrl: 'https://cdn/i.mp4' }, { pollInterval: 1 });
    expect(r.resultUrl).toBe('https://cdn/o.mp4');
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/ffmpeg/compress');
    expect(calls[1].url).toBe('https://api.octoway.ai/v1/ffmpeg/info?id=f1');
  });

  it('GPT-Image sync generation returns the body directly (no polling)', async () => {
    const { c, calls } = client([json({ created: 1, data: [{ url: 'https://cdn/i.png' }] })]);
    const r = await c.image.gptImage.syncCall.run({ prompt: 'a fox', model: 'gpt-image-2' } as any);
    expect(r.data[0].url).toBe('https://cdn/i.png');
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/images/generations');
    expect(calls).toHaveLength(1);
  });

  it('multipart: `image` array is sent as repeated `image[]` form fields with real files', async () => {
    const { c, calls } = client([json({ created: 1, data: [] })]);
    await c.image.gptImage.syncCallEdits.run({
      prompt: 'add a hat',
      image: [new Blob(['a'], { type: 'image/png' }), { data: new Uint8Array([1, 2, 3]), filename: 'b.png' }],
    } as any);
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/images/edits');
    expect(calls[0].headers['content-type']).toBeUndefined(); // 让 fetch 自己带 boundary
    const form = calls[0].form!;
    expect(form.getAll('image[]')).toHaveLength(2);
    expect(form.get('prompt')).toBe('add a hat');
    expect((form.getAll('image[]')[1] as File).name).toBe('b.png');
  });

  it('path variables are substituted into the URL and removed from the body (Gemini-style endpoint)', async () => {
    const { c, calls } = client([json({ candidates: [] })]);
    await c.image.nano.syncCall.run({
      model: 'gemini-2.5-flash-image',
      contents: [{ role: 'user', parts: [{ text: 'hi' }] }],
      generationConfig: { candidateCount: 1 },
    } as any);
    expect(calls[0].url).toBe('https://api.octoway.ai/v1beta/models/gemini-2.5-flash-image:generateContent');
    expect(calls[0].body.model).toBeUndefined();
    expect(calls[0].body.contents).toHaveLength(1);
  });

  it('a missing path variable fails before any request is made', async () => {
    const { c, calls } = client([json({})]);
    await expect(c.image.nano.syncCall.run({ contents: [] } as any)).rejects.toThrow(/missing required parameter "model"/);
    expect(calls).toHaveLength(0);
  });

  it('/v1/videos raw-async: reads task_id from the top level and polls /v1/videos/{id}', async () => {
    const { c, calls } = client([
      json({ id: 'v1', task_id: 'v1', status: 'PROCESSING', progress: 0 }),
      json({ id: 'v1', status: 'success', progress: 100, video_url: 'https://cdn/v.mp4' }),
    ]);
    const r = await c.video.minimax.textToVideo.run({ model: 'minimax-h3', prompt: 'x' } as any, { pollInterval: 1 });
    expect(r.resultUrl).toBe('https://cdn/v.mp4');
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/videos');
    expect(calls[1].url).toBe('https://api.octoway.ai/v1/videos/v1');
  });

  it('every generated capability exposes a descriptor whose path variables are all declared', async () => {
    const { c } = client([json({})]);
    const seen: string[] = [];
    const walk = (n: any) => {
      for (const v of Object.values(n)) {
        if (v && typeof v === 'object' && 'descriptor' in (v as any)) {
          const d = (v as any).descriptor;
          seen.push(d.id);
          const vars = [...d.path.matchAll(/\{(\w+)\}/g)].map((m) => m[1]);
          expect(d.pathVars ?? []).toEqual(expect.arrayContaining(vars));
        } else if (v && typeof v === 'object') walk(v);
      }
    };
    for (const k of ['image', 'video', 'music', 'asr', 'ffmpeg', 'tts'] as const) walk((c as any)[k]);
    expect(seen.length).toBeGreaterThanOrEqual(100);
    expect(new Set(seen).size).toBe(seen.length);
  });
});
