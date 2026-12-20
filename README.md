# Fastest CSV Dedupe Sprint in Node

Entry for make.fun competition `u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`.

`main.py` writes the judged artifact — a short, single-pass Node program that
de-duplicates CSV rows, keeping the header once and the first occurrence of
every row — to `/output/entry.txt`.

The program reads `/input/<id>.in`, ignores trailing blank lines, removes exact
duplicate rows compared as whole lines, preserves order, and writes
`/output/<id>.out` with every line newline-terminated.

MIT licensed.
