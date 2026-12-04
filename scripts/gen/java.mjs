// spec/openapi.json → java/src/main/java/ai/octoway/api/<Category>Api.java（每个分类一个文件）
import { mkdirSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { GENERATED_NOTICE, accessPath, assertUniqueAccess, camel, describe, loadSpec, pascal, repoRoot } from './spec.mjs';

const KEYWORDS = new Set(
  ('abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for goto if ' +
    'implements import instanceof int interface long native new package private protected public return short static strictfp super switch ' +
    'synchronized this throw throws transient try void volatile while true false null').split(' '),
);
// 这些名字在 Object 上是 final / 已存在的方法，不能被同名无参方法覆盖
const OBJECT_METHODS = new Set(['wait', 'notify', 'notifyAll', 'getClass', 'hashCode', 'equals', 'toString', 'clone', 'finalize']);
// Builder 自己占用的方法名：文档参数不许和它们重名（重名了得改文档，而不是悄悄吞掉）
const BUILDER_RESERVED = new Set(['build', 'put', 'builder']);

const safe = (n) => (KEYWORDS.has(n) || OBJECT_METHODS.has(n) ? `${n}_` : n);
const lit = (v) => JSON.stringify(v);
const isBinary = (s) => s.format === 'binary';
const isBinaryArray = (s) => s.type === 'array' && s.items?.format === 'binary';

// Javadoc 文本：转义 HTML、反斜杠（\u 在 Java 注释里也会被当作 unicode 转义）以及注释结束符。
function doc(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/\\/g, '&#92;')
    .replace(/\*\//g, '*&#47;')
    .replace(/@/g, '&#64;')
    .replace(/\s*\n\s*/g, ' ')
    .trim();
}

/** 参数的 Java 类型。integer / number / boolean 用原始类型：`.duration(5)` 这样的字面量直接能用，不会因为装箱类型对不上而编译失败。 */
function javaParam(s) {
  if (isBinary(s)) return { type: 'Upload', varargs: false, store: (v) => v, nullable: true };
  if (isBinaryArray(s)) return { type: 'Upload...', varargs: true, store: (v) => `Arrays.asList(${v})`, nullable: true };
  const one = (x) => {
    if (!x || x.oneOf) return null;
    switch (x.type) {
      case 'string':
        return 'String';
      case 'integer':
        return 'long';
      case 'number':
        return 'double';
      case 'boolean':
        return 'boolean';
      case 'array':
        return 'List<?>';
      case 'object':
        return 'Map<String, ?>';
      default:
        return null;
    }
  };
  let t = s.oneOf ? [...new Set(s.oneOf.map(one))] : [one(s)];
  t = t.length === 1 && t[0] ? t[0] : 'Object';
  const primitive = ['long', 'double', 'boolean'].includes(t);
  return { type: t, varargs: false, store: (v) => v, nullable: !primitive };
}

function params(spec, e) {
  const { props, required } = describe(spec, e);
  return Object.entries(props).map(([name, s]) => {
    if (!/^[A-Za-z_]\w*$/.test(name)) throw new Error(`${e.id}: parameter "${name}" is not a valid Java identifier`);
    const method = safe(name);
    if (BUILDER_RESERVED.has(method)) throw new Error(`${e.id}: parameter "${name}" collides with a builder method`);
    const enumNote = s.enum && s.enum.every((v) => typeof v === 'string') ? ` One of: ${s.enum.join(', ')}.` : '';
    return { name, method, ...javaParam(s), required: required.has(name), desc: `${doc(s.description)}${doc(enumNote) ? (s.description ? ' ' : '') + doc(enumNote.trim()) : ''}`.trim() };
  });
}

function descriptorExpr(spec, e) {
  const { pathVars, formNames } = describe(spec, e);
  let x = `Descriptor.of(${lit(e.id)}, ${lit(e.method)}, ${lit(e.path)})`;
  if (e.queryPath) x += `.queryPath(${lit(e.queryPath)})`;
  if (e.contentType === 'multipart/form-data') x += '.multipart()';
  if (e.task) x += `.task(${lit(e.task)})`;
  if (pathVars.length) x += `.pathVars(${pathVars.map(lit).join(', ')})`;
  for (const [k, v] of Object.entries(formNames)) x += `.formName(${lit(k)}, ${lit(v)})`;
  return x;
}

function leafClass(spec, e, cls, indent) {
  const ps = params(spec, e);
  const direct = e.mode === 'sync';
  const base = direct ? 'DirectCapability' : 'TaskCapability';
  const title = doc(spec.components.schemas[e.requestSchema].title ?? e.id);
  const req = `${cls}.Request`;
  const out = [];
  out.push(`/**\n * ${title}.\n *\n * <p><code>${doc(e.method)} ${doc(e.path)}</code>\n */\n`);
  out.push(`public static final class ${cls} extends ${base}<${req}> {\n`);
  out.push(`    private static final Descriptor DESCRIPTOR = ${descriptorExpr(spec, e)};\n\n`);
  out.push(`    ${cls}(HttpCore http) {\n        super(http, DESCRIPTOR);\n    }\n\n`);
  out.push(`    /** Parameters of this call. Use {@link #builder()}. */\n`);
  out.push(`    public static final class Request extends RequestParams {\n`);
  out.push(`        private Request(Map<String, Object> values) {\n            super(values);\n        }\n\n`);
  out.push(`        public static Builder builder() {\n            return new Builder();\n        }\n\n`);
  out.push(`        /** Builds a {@link Request}. Unset optional parameters are simply not sent. */\n`);
  out.push(`        public static final class Builder {\n            private final Map<String, Object> values = new LinkedHashMap<String, Object>();\n\n`);
  for (const p of ps) {
    out.push(`            /** ${p.desc || doc(p.name)}${p.required ? ' Required.' : ''} */\n`);
    out.push(`            public Builder ${p.method}(${p.type} value) {\n`);
    const v = p.varargs ? 'value' : 'value';
    out.push(
      p.nullable
        ? `                if (value != null) {\n                    values.put(${lit(p.name)}, ${p.store(v)});\n                }\n`
        : `                values.put(${lit(p.name)}, ${p.store(v)});\n`,
    );
    out.push(`                return this;\n            }\n\n`);
  }
  out.push(`            /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */\n`);
  out.push(`            public Builder put(String name, Object value) {\n                if (value != null) {\n                    values.put(name, value);\n                }\n                return this;\n            }\n\n`);
  const req_ = ps.filter((p) => p.required).map((p) => lit(p.name));
  out.push(`            /** Fails right away (before any request) when a required parameter is missing. */\n`);
  out.push(`            public Request build() {\n`);
  if (req_.length) out.push(`                RequestParams.require(values, ${lit(e.id)}, ${req_.join(', ')});\n`);
  out.push(`                return new Request(values);\n            }\n        }\n    }\n}\n`);
  return out.join('').split('\n').map((l) => (l ? indent + l : l)).join('\n');
}

export function generateJava(spec = loadSpec()) {
  const entries = spec['x-octoway-capabilities'];
  assertUniqueAccess(entries, camel);

  const tree = {};
  for (const e of entries) {
    const path = accessPath(e);
    let node = tree;
    for (const seg of path.slice(0, -1)) node = node[seg] ??= {};
    node[path.at(-1)] = e;
  }

  const dir = join(repoRoot, 'java', 'src', 'main', 'java', 'ai', 'octoway', 'api');
  mkdirSync(dir, { recursive: true });
  for (const f of readdirSync(dir)) if (f.endsWith('Api.java')) rmSync(join(dir, f)); // 不留已删除分类的旧文件

  const files = [];
  for (const [top, children] of Object.entries(tree)) {
    const topCls = `${pascal(top)}Api`;
    const used = new Set();
    const unique = (n) => {
      if (used.has(n)) throw new Error(`${topCls}: class name collision: ${n}`);
      used.add(n);
      return n;
    };
    const body = []; // 嵌套类
    const nsOf = (node, trail) => {
      // 返回 { cls, fields }：fields = [method, type]
      const fields = [];
      for (const [k, v] of Object.entries(node)) {
        if (v && v.id) {
          const cls = unique(pascal([...trail, k].join(' ')));
          body.push(leafClass(spec, v, cls, '    '));
          fields.push([safe(camel(k)), cls]);
        } else {
          const child = nsOf(v, [...trail, k]);
          fields.push([safe(camel(k)), child]);
        }
      }
      if (trail.length === 0) return fields;
      const cls = unique(`${pascal(trail.join(' '))}Ns`);
      body.push(nsClass(cls, fields));
      return cls;
    };
    const nsClass = (cls, fields) =>
      `    public static final class ${cls} {\n` +
      fields.map(([m, t]) => `        private final ${t} ${m};\n`).join('') +
      `\n        ${cls}(HttpCore http) {\n` +
      fields.map(([m, t]) => `            this.${m} = new ${t}(http);\n`).join('') +
      `        }\n` +
      fields.map(([m, t]) => `\n        public ${t} ${m}() {\n            return ${m};\n        }\n`).join('') +
      `    }\n`;

    const topFields = nsOf(children, []);
    const out = [];
    out.push(`// ${GENERATED_NOTICE}\n// Source: spec/openapi.json\n`);
    out.push(`package ai.octoway.api;\n\n`);
    out.push(`import ai.octoway.Upload;\nimport ai.octoway.internal.Descriptor;\nimport ai.octoway.internal.DirectCapability;\nimport ai.octoway.internal.HttpCore;\nimport ai.octoway.internal.RequestParams;\nimport ai.octoway.internal.TaskCapability;\n`);
    out.push(`import java.util.Arrays;\nimport java.util.LinkedHashMap;\nimport java.util.List;\nimport java.util.Map;\n\n`);
    out.push(`/** <code>client.${top}()</code>: generated from the spec. */\n`);
    out.push(`@SuppressWarnings({"unused", "rawtypes"})\npublic final class ${topCls} {\n`);
    out.push(topFields.map(([m, t]) => `    private final ${t} ${m};\n`).join(''));
    out.push(`\n    /** Created by the client; not meant to be called directly. */\n    public ${topCls}(HttpCore http) {\n`);
    out.push(topFields.map(([m, t]) => `        this.${m} = new ${t}(http);\n`).join(''));
    out.push(`    }\n`);
    out.push(topFields.map(([m, t]) => `\n    public ${t} ${m}() {\n        return ${m};\n    }\n`).join(''));
    out.push(`\n${body.join('\n')}`);
    out.push(`}\n`);
    const file = join(dir, `${topCls}.java`);
    writeFileSync(file, out.join(''));
    files.push(file);
  }
  return { files, capabilities: entries.length };
}
