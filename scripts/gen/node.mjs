// spec/openapi.json → node/src/generated/capabilities.ts
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import {
  GENERATED_NOTICE,
  accessPath,
  assertUniqueAccess,
  camel,
  describe,
  loadSpec,
  pascal,
  repoRoot,
} from './spec.mjs';

const IDENT = /^[A-Za-z_$][\w$]*$/;
const key = (k) => (IDENT.test(k) ? k : JSON.stringify(k));
const doc = (text, indent = '') => {
  if (!text) return '';
  const t = String(text).replace(/\*\//g, '*\\/').replace(/\s*\n\s*/g, ' ').trim();
  return `${indent}/** ${t} */\n`;
};

function tsType(s) {
  if (!s || Object.keys(s).filter((k) => !k.startsWith('x-') && k !== 'description').length === 0) return 'unknown';
  if (s.oneOf) return s.oneOf.map(tsType).join(' | ');
  if (s.enum) return s.enum.map((v) => JSON.stringify(v)).join(' | ');
  switch (s.type) {
    case 'string':
      return s.format === 'binary' ? 'Uploadable' : 'string';
    case 'number':
    case 'integer':
      return 'number';
    case 'boolean':
      return 'boolean';
    case 'null':
      return 'null';
    case 'array':
      return `Array<${tsType(s.items)}>`;
    case 'object':
      return 'Record<string, unknown>';
    default:
      return 'unknown';
  }
}

function requestInterface(spec, entry) {
  const { schema, props, required } = describe(spec, entry);
  const lines = [];
  lines.push(doc(`${schema.title ?? entry.id}`));
  lines.push(`export interface ${entry.requestSchema} {\n`);
  for (const [name, s] of Object.entries(props)) {
    lines.push(doc(s.description, '  '));
    lines.push(`  ${key(name)}${required.has(name) ? '' : '?'}: ${tsType(s)};\n`);
  }
  lines.push('  /** Fields not listed here are passed through unchanged. */\n  [key: string]: unknown;\n}\n');
  return lines.join('');
}

function descriptorLiteral(spec, entry) {
  const { pathVars, formNames } = describe(spec, entry);
  const d = {
    id: entry.id,
    mode: entry.mode,
    method: entry.method,
    path: entry.path,
    ...(entry.queryPath ? { queryPath: entry.queryPath } : {}),
    contentType: entry.contentType,
    ...(entry.task ? { task: entry.task } : {}),
    ...(pathVars.length ? { pathVars } : {}),
    ...(Object.keys(formNames).length ? { formNames } : {}),
  };
  return JSON.stringify(d);
}

export function generateNode(spec = loadSpec()) {
  const entries = spec['x-octoway-capabilities'];
  assertUniqueAccess(entries, camel);

  // 访问树
  const tree = {};
  for (const e of entries) {
    const path = accessPath(e).map(camel);
    let node = tree;
    for (const seg of path.slice(0, -1)) node = node[seg] ??= {};
    node[path.at(-1)] = e;
  }

  const typeOf = (e) => (e.mode === 'sync' ? `SyncCapability<${e.requestSchema}>` : `AsyncCapability<${e.requestSchema}>`);
  const treeType = (node, indent) =>
    Object.entries(node)
      .map(([k, v]) =>
        v && v.id
          ? `${doc(`${v.title?.en ?? v.id} — \`${v.method} ${v.path}\``, indent)}${indent}${key(k)}: ${typeOf(v)};\n`
          : `${indent}${key(k)}: {\n${treeType(v, indent + '  ')}${indent}};\n`,
      )
      .join('');
  const treeValue = (node, indent) =>
    Object.entries(node)
      .map(([k, v]) =>
        v && v.id
          ? `${indent}${key(k)}: ${v.mode === 'sync' ? 'sync' : 'async'}(${descriptorLiteral(spec, v)}),\n`
          : `${indent}${key(k)}: {\n${treeValue(v, indent + '  ')}${indent}},\n`,
      )
      .join('');

  const out = [];
  out.push(`// ${GENERATED_NOTICE}\n`);
  out.push(`// Source: spec/openapi.json — ${entries.length} capabilities.\n`);
  out.push(`/* eslint-disable */\n`);
  out.push(`import { AsyncCapability, SyncCapability, type Descriptor, type Uploadable } from '../core/capability.js';\n`);
  out.push(`import type { HttpClient } from '../core/http.js';\n\n`);
  for (const e of entries) out.push(requestInterface(spec, e), '\n');
  out.push(`/** client.image / video / music / asr / ffmpeg / tts */\nexport interface CapabilityTree {\n${treeType(tree, '  ')}}\n\n`);
  out.push(`export function buildCapabilities(http: HttpClient): CapabilityTree {\n`);
  out.push(`  const async = <R>(d: Descriptor) => new AsyncCapability<R>(http, d);\n`);
  out.push(`  const sync = <R>(d: Descriptor) => new SyncCapability<R>(http, d);\n`);
  out.push(`  return {\n${treeValue(tree, '    ')}  } as unknown as CapabilityTree;\n}\n`);

  const file = join(repoRoot, 'node', 'src', 'generated', 'capabilities.ts');
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, out.join(''));
  return { file, capabilities: entries.length };
}
