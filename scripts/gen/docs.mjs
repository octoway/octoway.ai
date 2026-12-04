// spec/openapi.json → docs/reference/<分类>.md（每个能力：端点、三种语言的调用方式、参数表）
// 手写文档（docs/*.md）在 docs/ 根目录，不会被这里覆盖。
import { mkdirSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { accessPath, assertUniqueAccess, camel, describe, loadSpec, repoRoot, snake } from './spec.mjs';

const TITLES = {
  image: 'Image generation',
  video: 'Video generation',
  music: 'Music generation',
  asr: 'Speech recognition',
  tts: 'Text to speech',
  ffmpeg: 'FFmpeg media processing',
};

function typeOf(s) {
  if (!s || Object.keys(s).filter((k) => !k.startsWith('x-') && k !== 'description').length === 0) return 'any';
  if (s.oneOf) return [...new Set(s.oneOf.map(typeOf))].join(' \\| ');
  if (s.enum) return s.enum.map((v) => `\`${v}\``).join(' \\| ');
  switch (s.type) {
    case 'string':
      return s.format === 'binary' ? 'file' : 'string';
    case 'integer':
      return 'integer';
    case 'number':
      return 'number';
    case 'boolean':
      return 'boolean';
    case 'array':
      return `${typeOf(s.items)}[]`;
    case 'object':
      return 'object';
    default:
      return 'any';
  }
}

const cell = (t) => String(t ?? '').replace(/\|/g, '\\|').replace(/\s*\n\s*/g, ' ').trim();

function entrySection(spec, e) {
  const { props, required } = describe(spec, e);
  const path = accessPath(e);
  const node = ['client', ...path.map(camel)].join('.');
  const py = ['client', ...path.map(snake)].join('.');
  const java = `client${path.map((p) => `.${camel(p)}()`).join('')}`;
  const title = spec.components.schemas[e.requestSchema].title ?? e.id;
  const verb = e.mode === 'sync' ? 'returns the result directly' : 'submits a task and polls until it ends';
  const out = [];
  out.push(`### ${title}\n\n`);
  out.push(`\`${e.method} ${e.path}\` — ${e.mode === 'sync' ? 'synchronous' : 'asynchronous (submit, then poll)'}; \`run\` ${verb}.\n\n`);
  out.push('| Language | Call |\n| --- | --- |\n');
  out.push(`| Node | \`${node}.run({ ... })\` |\n`);
  out.push(`| Python | \`${py}.run(...)\` |\n`);
  out.push(`| Java | \`${java}.run(Request.builder()...build())\` |\n\n`);
  const rows = Object.entries(props);
  if (rows.length) {
    out.push('| Parameter | Type | Required | Description |\n| --- | --- | --- | --- |\n');
    for (const [name, s] of rows) {
      out.push(`| \`${name}\` | ${typeOf(s)} | ${required.has(name) ? 'yes' : 'no'} | ${cell(s.description)} |\n`);
    }
    out.push('\n');
  }
  return out.join('');
}

export function generateDocs(spec = loadSpec()) {
  const entries = spec['x-octoway-capabilities'];
  assertUniqueAccess(entries, camel);
  const dir = join(repoRoot, 'docs', 'reference');
  mkdirSync(dir, { recursive: true });
  for (const f of readdirSync(dir)) if (f.endsWith('.md')) rmSync(join(dir, f)); // 不留已删除分类的旧页面

  const byTop = {};
  for (const e of entries) (byTop[accessPath(e)[0]] ??= []).push(e);

  const files = [];
  for (const [top, list] of Object.entries(byTop)) {
    const out = [];
    out.push(`<!-- GENERATED FILE — do not edit by hand. Regenerate with \`node scripts/gen/index.mjs docs\`. -->\n`);
    out.push(`# ${TITLES[top] ?? top}\n\n`);
    out.push(
      `${list.length} capabilit${list.length === 1 ? 'y' : 'ies'}. Every method is available in the Node, Python and Java SDKs with the same name ` +
        `(\`camelCase\` in Node and Java, \`snake_case\` in Python). Asynchronous capabilities also have \`submit\` (returns a task) next to \`run\`. ` +
        `See [Tasks](../tasks.md) for how waiting works.\n\n`,
    );
    const byModel = {};
    for (const e of list) (byModel[accessPath(e).slice(0, -1).join('/')] ??= []).push(e);
    for (const [model, items] of Object.entries(byModel)) {
      if (model && model !== top) out.push(`## ${model.split('/').slice(1).join(' / ')}\n\n`);
      for (const e of items) out.push(entrySection(spec, e));
    }
    const file = join(dir, `${top}.md`);
    writeFileSync(file, out.join('').replace(/\n{3,}/g, '\n\n'));
    files.push(file);
  }
  const llms = generateLlms();
  return { files: [...files, ...llms.files], capabilities: entries.length };
}

// ---- llms.txt / llms-full.txt：给 AI 助手读的入口与全文（由 docs/ 生成，保持同步） ----
import { existsSync, readFileSync } from 'node:fs';

const REPO_URL = 'https://github.com/octoway/octoway.ai';
const raw = (p) => `${REPO_URL}/blob/main/${p}`;

const GUIDES = [
  ['docs/getting-started.md', 'Getting started', 'Install, authenticate, first chat call and first video job in Node.js, Python and Java.'],
  ['docs/tasks.md', 'Tasks', 'How asynchronous jobs work: submit, poll, wait, timeouts, retries.'],
  ['docs/errors.md', 'Errors', 'Every error class and what triggers it, in all three languages.'],
];

export function generateLlms() {
  const refDir = join(repoRoot, 'docs', 'reference');
  const refs = readdirSync(refDir).filter((f) => f.endsWith('.md')).sort();
  const name = (f) => f.replace(/\.md$/, '');

  const index = [];
  index.push('# Octoway SDKs\n\n');
  index.push(
    '> Official Node.js, Python and Java SDKs for the Octoway API gateway: chat (OpenAI, Anthropic and Responses protocols), image, video, music, speech recognition, text-to-speech and FFmpeg processing behind one API key. Authenticate with an API key; the server is https://api.octoway.ai.\n\n',
  );
  index.push('## Guides\n\n');
  for (const [p, title, desc] of GUIDES) index.push(`- [${title}](${raw(p)}): ${desc}\n`);
  index.push('\n## SDKs\n\n');
  index.push(`- [Node.js](${raw('node/README.md')}): \`new Octoway()\`, ESM and CommonJS, Node 18+\n`);
  index.push(`- [Python](${raw('python/README.md')}): \`Octoway\` and \`AsyncOctoway\`, Python 3.9+\n`);
  index.push(`- [Java](${raw('java/README.md')}): \`Octoway.create()\`, Java 8+\n`);
  index.push('\n## Reference (one page per category, every model capability and parameter)\n\n');
  for (const f of refs) index.push(`- [${TITLES[name(f)] ?? name(f)}](${raw(`docs/reference/${f}`)})\n`);
  index.push('\n## Optional\n\n');
  index.push(`- [OpenAPI spec](${raw('spec/openapi.json')}): the machine-readable source all three SDKs are generated from\n`);
  index.push(`- [Examples](${REPO_URL}/tree/main/examples): runnable chat and video examples\n`);
  index.push(`- [Full documentation in one file](${raw('llms-full.txt')})\n`);
  writeFileSync(join(repoRoot, 'llms.txt'), index.join(''));

  const full = [];
  full.push('# Octoway SDKs: full documentation\n\n');
  const parts = [...GUIDES.map(([p]) => p), ...refs.map((f) => `docs/reference/${f}`)];
  for (const p of parts) {
    const file = join(repoRoot, p);
    if (!existsSync(file)) throw new Error(`llms-full: missing ${p}`);
    const body = readFileSync(file, 'utf8').replace(/<!--[\s\S]*?-->\n?/g, '').trim();
    full.push(`\n\n<!-- source: ${p} -->\n\n${body}\n`);
  }
  writeFileSync(join(repoRoot, 'llms-full.txt'), full.join(''));
  return { files: [join(repoRoot, 'llms.txt'), join(repoRoot, 'llms-full.txt')] };
}
