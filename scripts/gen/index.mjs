// node scripts/gen/index.mjs [node|python|java|docs ...]   不带参数 = 全部已实现的语言
import { generateNode } from './node.mjs';
import { generateDocs } from './docs.mjs';
import { generateJava } from './java.mjs';
import { generatePython } from './python.mjs';
import { loadSpec } from './spec.mjs';

const generators = { node: generateNode, python: generatePython, java: generateJava, docs: generateDocs };
const want = process.argv.slice(2);
const targets = want.length ? want : Object.keys(generators);
const spec = loadSpec();
for (const t of targets) {
  if (!generators[t]) {
    console.error(`unknown or not yet implemented target: ${t}`);
    process.exitCode = 1;
    continue;
  }
  const r = generators[t](spec);
  console.log(`${t}: ${r.capabilities} capabilities -> ${r.file ?? r.files.join(", ")}`);
}
