// spec/openapi.json → python/src/octoway/_generated.py
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { GENERATED_NOTICE, accessPath, assertUniqueAccess, describe, loadSpec, pascal, repoRoot, snake } from './spec.mjs';

const KEYWORDS = new Set(
  'False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'.split(
    ' ',
  ),
);
// 生成的方法自己占用的名字：文档参数不许和它们重名（重名了得改文档，而不是悄悄吞掉）
const RESERVED = new Set(['self', 'extra', 'request_options', 'poll_interval', 'max_poll_interval', 'wait_timeout', 'on_update']);
const IMPORTED = new Set(['Task', 'AsyncTask', 'TaskResult', 'Descriptor', 'Uploadable', 'RequestOptions', 'Any']);

const pyLit = (v) => JSON.stringify(v).replace(/\bnull\b/g, 'None').replace(/\btrue\b/g, 'True').replace(/\bfalse\b/g, 'False');
const docText = (s) => String(s ?? '').replace(/\\/g, '\\\\').replace(/"""/g, '\\"\\"\\"').replace(/\s*\n\s*/g, ' ').trim();

function pyType(s) {
  if (!s || Object.keys(s).filter((k) => !k.startsWith('x-') && k !== 'description').length === 0) return 'Any';
  if (s.oneOf) {
    const parts = [...new Set(s.oneOf.map(pyType))];
    return parts.length === 1 ? parts[0] : `Union[${parts.join(', ')}]`;
  }
  if (s.enum) return s.enum.every((v) => typeof v === 'string') ? `Literal[${s.enum.map(pyLit).join(', ')}]` : 'Any';
  switch (s.type) {
    case 'string':
      return s.format === 'binary' ? 'Uploadable' : 'str';
    case 'number':
      return 'float';
    case 'integer':
      return 'int';
    case 'boolean':
      return 'bool';
    case 'null':
      return 'None';
    case 'array':
      return `List[${pyType(s.items)}]`;
    case 'object':
      return 'Dict[str, Any]';
    default:
      return 'Any';
  }
}

const isBinary = (s) => s.format === 'binary' || (s.type === 'array' && s.items?.format === 'binary');

function params(spec, e) {
  const { props, required } = describe(spec, e);
  return Object.entries(props).map(([name, s]) => {
    let local = KEYWORDS.has(name) ? `${name}_` : name;
    if (RESERVED.has(local)) throw new Error(`${e.id}: parameter "${name}" collides with a generated argument name`);
    if (!/^[A-Za-z_]\w*$/.test(local)) throw new Error(`${e.id}: parameter "${name}" is not a valid Python identifier`);
    return { name, local, type: pyType(s), required: required.has(name), desc: s.description, binary: isBinary(s) };
  });
}

function signature(ps, extraKw) {
  const parts = ps.map((p) => (p.required ? `${p.local}: ${p.type}` : `${p.local}: Optional[${p.type}] = None`));
  return ['*', ...parts, ...extraKw, '**extra: Any'];
}

function argsDoc(ps) {
  const lines = ps.filter((p) => p.desc).map((p) => `            ${p.local}: ${docText(p.desc)}`);
  return lines.length ? `\n\n        Args:\n${lines.join('\n')}` : '';
}

const bodyDict = (ps) => `{${ps.map((p) => `${JSON.stringify(p.name)}: ${p.local}`).join(', ')}}`;

function descriptor(spec, e) {
  const { pathVars, formNames, props } = describe(spec, e);
  const fileFields = Object.entries(props).filter(([, s]) => isBinary(s)).map(([k]) => k);
  const tup = (a) => (a.length ? `(${a.map((x) => JSON.stringify(x)).join(', ')},)` : '()');
  const f = [
    `id=${pyLit(e.id)}`,
    `mode=${pyLit(e.mode)}`,
    `method=${pyLit(e.method)}`,
    `path=${pyLit(e.path)}`,
    ...(e.queryPath ? [`query_path=${pyLit(e.queryPath)}`] : []),
    `content_type=${pyLit(e.contentType)}`,
    ...(e.task ? [`task=${pyLit(e.task)}`] : []),
    ...(pathVars.length ? [`path_vars=${tup(pathVars)}`] : []),
    ...(Object.keys(formNames).length ? [`form_names=${pyLit(formNames)}`] : []),
    ...(fileFields.length ? [`file_fields=${tup(fileFields)}`] : []),
  ];
  return `Descriptor(${f.join(', ')})`;
}

function capabilityClass(spec, e, isAsync) {
  const ps = params(spec, e);
  const base = e.requestSchema.replace(/Request$/, '');
  if (IMPORTED.has(base)) throw new Error(`class name collision: ${base}`);
  const name = (isAsync ? 'Async' : '') + base;
  const kind = e.mode === 'sync' ? 'Direct' : 'Task';
  const baseCls = `${isAsync ? 'Async' : ''}${kind}Capability`;
  const aw = isAsync ? 'async ' : '';
  const await_ = isAsync ? 'await ' : '';
  const title = docText(`${spec.components.schemas[e.requestSchema].title ?? e.id}`);
  const out = [];
  out.push(`class ${name}(${baseCls}):\n`);
  out.push(`    """${title}.\n\n    \`\`${e.method} ${e.path}\`\`\n    """\n\n`);
  out.push(`    D = ${descriptor(spec, e)}\n\n`);
  const common = ['request_options: Optional[RequestOptions] = None'];
  if (kind === 'Task') {
    const taskT = isAsync ? 'AsyncTask' : 'Task';
    out.push(`    ${aw}def submit(self, ${signature(ps, common).join(', ')}) -> ${taskT}:\n`);
    out.push(`        """Submit only and return a :class:\`${taskT}\` right away (use \`\`task.wait()\`\` / \`\`task.get()\`\`).${argsDoc(ps)}\n        """\n`);
    out.push(`        return ${await_}self._submit(clean(${bodyDict(ps)}, extra), request_options)\n\n`);
    const wait = ['poll_interval: float = 3.0', 'max_poll_interval: float = 15.0', 'wait_timeout: float = 1800.0', 'on_update: Optional[OnUpdate] = None'];
    out.push(`    ${aw}def run(self, ${signature(ps, [...common, ...wait]).join(', ')}) -> TaskResult:\n`);
    out.push(`        """Submit and wait for completion (the common case). Raises \`\`TaskFailedError\`\` if the task fails.${argsDoc(ps)}\n        """\n`);
    out.push(`        return ${await_}self._run(\n            clean(${bodyDict(ps)}, extra), request_options,\n            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,\n        )\n`);
  } else {
    out.push(`    ${aw}def run(self, ${signature(ps, common).join(', ')}) -> Any:\n`);
    out.push(`        """Send the request and return the result directly (no polling).${argsDoc(ps)}\n        """\n`);
    out.push(`        return ${await_}self._run(clean(${bodyDict(ps)}, extra), request_options)\n`);
  }
  return out.join('');
}

export function generatePython(spec = loadSpec()) {
  const entries = spec['x-octoway-capabilities'];
  assertUniqueAccess(entries, snake);

  const tree = {};
  for (const e of entries) {
    const path = accessPath(e).map(snake);
    let node = tree;
    for (const seg of path.slice(0, -1)) node = node[seg] ??= {};
    node[path.at(-1)] = e;
  }

  // 命名空间类：Ns<Path> / AsyncNs<Path>
  const nsClasses = (isAsync) => {
    const out = [];
    const walk = (node, trail) => {
      const lines = [];
      for (const [k, v] of Object.entries(node)) {
        if (v && v.id) {
          const cls = (isAsync ? 'Async' : '') + v.requestSchema.replace(/Request$/, '');
          lines.push(`        self.${k} = ${cls}(http)\n`);
        } else {
          const child = walk(v, [...trail, k]);
          lines.push(`        self.${k} = ${child}(http)\n`);
        }
      }
      const cls = `${isAsync ? 'Async' : ''}Ns${trail.map(pascal).join('')}`;
      out.push(`class ${cls}:\n    def __init__(self, http: ${isAsync ? 'AsyncHttp' : 'SyncHttp'}) -> None:\n${lines.join('')}\n\n`);
      return cls;
    };
    const top = [];
    for (const [k, v] of Object.entries(tree)) top.push([k, walk(v, [k])]);
    out.push(
      `class ${isAsync ? 'Async' : ''}CapabilityNamespaces:\n` +
        `    """\`\`client.image\`\` / \`\`video\`\` / \`\`music\`\` / \`\`asr\`\` / \`\`ffmpeg\`\` / \`\`tts\`\`, generated from the spec."""\n\n` +
        top.map(([k, c]) => `    ${k}: ${c}\n`).join('') +
        `\n    def _init_namespaces(self, http: ${isAsync ? 'AsyncHttp' : 'SyncHttp'}) -> None:\n` +
        top.map(([k, c]) => `        self.${k} = ${c}(http)\n`).join('') +
        '\n',
    );
    return out.join('');
  };

  const out = [];
  out.push(`# ${GENERATED_NOTICE}\n# Source: spec/openapi.json — ${entries.length} capabilities.\n`);
  out.push('# ruff: noqa\n# fmt: off\n"""Generated capability classes."""\n\nfrom __future__ import annotations\n\n');
  out.push('from typing import Any, Dict, List, Literal, Optional, Union\n\n');
  out.push('from ._capability import (\n    AsyncDirectCapability,\n    AsyncTaskCapability,\n    Descriptor,\n    DirectCapability,\n    TaskCapability,\n    Uploadable,\n    clean,\n)\n');
  out.push('from ._http import AsyncHttp, RequestOptions, SyncHttp\nfrom ._task import AsyncTask, OnUpdate, Task, TaskResult\n\n\n');
  for (const isAsync of [false, true]) {
    for (const e of entries) out.push(capabilityClass(spec, e, isAsync), '\n\n');
    out.push(nsClasses(isAsync), '\n');
  }
  const file = join(repoRoot, 'python', 'src', 'octoway', '_generated.py');
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, out.join('').replace(/\n{4,}/g, '\n\n\n'));
  return { file, capabilities: entries.length };
}
