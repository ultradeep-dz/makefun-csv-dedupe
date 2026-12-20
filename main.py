"""CSV Dedupe entry for make.fun.

Writes a Node.js deduplicator to /output/entry.txt as required by the competition
harness. The program reads /input/<id>.in, removes exact duplicate rows (whole-line
comparison, preserving order and the header), and writes /output/<id>.out.
"""

PROGRAM = """\
import { readFileSync, writeFileSync } from 'node:fs';

const id = process.argv[2];
const text = readFileSync(`/input/${id}.in`, 'utf8');
const lines = text.split('\\n');
while (lines.length && lines[lines.length - 1] === '') lines.pop();
const header = lines.shift();
const seen = new Set();
const kept = [];
for (const row of lines) {
  if (seen.has(row)) continue;
  seen.add(row);
  kept.push(row);
}
writeFileSync(`/output/${id}.out`, [header, ...kept].join('\\n') + '\\n');
"""

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)
