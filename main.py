#!/usr/bin/env python3
"""Writes the judged artifact: a complete Node program (main.mjs text)
that deduplicates CSV rows in O(n). Gate: entry.txt 1-1000 chars."""
import os
from pathlib import Path

ENTRY = """// main.mjs - O(n) CSV dedupe: one read, one Set pass, one write.
// Rows compare as whole lines (per spec), so no CSV parser is needed.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

const id = process.argv[2]
  ?? readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header once, unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) { seen.add(row); out.push(row); } // first wins
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""


def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    for needle in ("main.mjs", "readFileSync", "writeFileSync",
                   "/input/", "/output/", "new Set()",
                   "lines.pop()", "seen.has(row)"):
        assert needle in text, needle
    assert text.endswith("\n") and "\t" not in text


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
