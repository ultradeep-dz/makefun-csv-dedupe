"""Entry for make.fun "Fastest CSV Dedupe Sprint in Node".

The judged artifact is the short Node program below: a correct, single-pass
CSV de-duplicator that keeps the first occurrence of each row. This wrapper
writes that program's source text to /output/entry.txt, as the harness asks.
"""

import os

PROGRAM = """\
import { readFileSync, writeFileSync } from 'node:fs';

// Read the whole CSV, split into lines once, and drop trailing blank lines.
const id = process.argv[2];
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
while (lines.length > 0 && lines[lines.length - 1] === '') lines.pop();

// The header is printed once, unchanged; data rows are compared whole.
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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)
