// Parse every mermaid fenced block in README.md, docs/ and .github/ with the real Mermaid parser.
// Usage: cd tools/mermaid-check && npm ci && node check.mjs   (exit 1 if any diagram fails to parse)
import { JSDOM } from "jsdom";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const dom = new JSDOM("<!DOCTYPE html><html><body></body></html>");
globalThis.window = dom.window;
globalThis.document = dom.window.document;
try { globalThis.navigator = dom.window.navigator; } catch { /* Node already defines navigator */ }
const { default: mermaid } = await import("mermaid");
mermaid.initialize({ startOnLoad: false });

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
const files = [];
const walk = (dir) => {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if ([".git", "node_modules"].includes(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith(".md")) files.push(p);
  }
};
walk(root);

let total = 0, bad = 0;
for (const f of files.sort()) {
  const text = fs.readFileSync(f, "utf8");
  const re = /```mermaid\r?\n([\s\S]*?)```/g;
  let m, i = 0;
  while ((m = re.exec(text))) {
    i++; total++;
    const line = text.slice(0, m.index).split("\n").length;
    try {
      await mermaid.parse(m[1]);
    } catch (err) {
      bad++;
      console.log(`FAIL ${path.relative(root, f)} block ${i} (line ${line}): ${String(err.message || err).split("\n").slice(0, 4).join(" | ")}`);
    }
  }
}
console.log(`parsed ${total} mermaid diagrams in ${files.length} files, ${bad} failed`);
process.exit(bad ? 1 : 0);
