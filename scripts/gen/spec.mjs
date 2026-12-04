// 三种语言生成器共用：读 spec、统一命名。命名只在这里定义，Node / Python / Java 的方法名才能一一对应。
import { readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

export const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..', '..');

export function loadSpec(file = join(repoRoot, 'spec', 'openapi.json')) {
  return JSON.parse(readFileSync(file, 'utf8'));
}

/**
 * 文档 slug → SDK 里的名字。文档站里 GPT-Image 的路由 slug 仍是 `sora`（与视频的 `sora2` 并存），
 * 在 SDK 里叫 `sora` 会和 Sora 视频混淆，所以改用对外展示名。
 */
const MODEL_ALIAS = { sora: 'gpt-image' };

const words = (s) => String(s).split(/[^A-Za-z0-9]+/).filter(Boolean);
const lead = (n) => (/^[0-9]/.test(n) ? `_${n}` : n);

export const camel = (s) => {
  const w = words(s).map((x) => x.toLowerCase());
  return lead(w.map((x, i) => (i === 0 ? x : x[0].toUpperCase() + x.slice(1))).join(''));
};
export const pascal = (s) => words(s).map((x) => x[0].toUpperCase() + x.slice(1)).join('');
export const snake = (s) => lead(words(s).map((x) => x.toLowerCase()).join('_'));

/**
 * 能力在客户端上的访问路径：
 *   图片 / 视频 / 音乐 / 语音识别：client.<category>.<model>.<capability>
 *   FFmpeg：client.ffmpeg.<operation>   TTS：client.tts.<capability>
 * 返回原始 slug 数组（各语言自己转 camel / snake）。
 */
export function accessPath(entry) {
  if (entry.category === 'media') return ['ffmpeg', entry.capability];
  if (entry.category === 'tts') return ['tts', entry.capability];
  return [entry.category, MODEL_ALIAS[entry.model] ?? entry.model, entry.capability];
}

/** 校验没有两个能力落在同一个访问路径上（某一种命名风格下也不能撞）。 */
export function assertUniqueAccess(entries, style) {
  const seen = new Map();
  for (const e of entries) {
    const key = accessPath(e).map(style).join('.');
    if (seen.has(key)) throw new Error(`access path collision: ${key} (${seen.get(key)} vs ${e.id})`);
    seen.set(key, e.id);
  }
}

/** 从 schema 取出生成需要的信息。 */
export function describe(spec, entry) {
  const schema = spec.components.schemas[entry.requestSchema];
  // A fixed `task` value (Suno) is injected by the runtime from the descriptor, so callers never pass it.
  const props = Object.fromEntries(
    Object.entries(schema.properties ?? {}).filter(([k]) => !(entry.task && k === 'task')),
  );
  const pathVars = Object.entries(props).filter(([, s]) => s['x-in'] === 'path').map(([k]) => k);
  const formNames = Object.fromEntries(
    Object.entries(props).filter(([, s]) => s['x-form-field']).map(([k, s]) => [k, s['x-form-field']]),
  );
  return { schema, props, required: new Set((schema.required ?? []).filter((k) => k in props)), pathVars, formNames };
}

export const GENERATED_NOTICE =
  'GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs` after updating spec/openapi.json.';
