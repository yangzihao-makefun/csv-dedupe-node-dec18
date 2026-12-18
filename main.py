#!/usr/bin/env python3
"""CSV dedupe sprint, judged as text.

The entry text is a Node program: rows compared
as whole lines, header printed once unchanged,
first occurrence kept in original order. A Set
gives one pass with no quadratic scans, and
the trailing newline is normalised so output
ends cleanly either way. Nothing is trimmed
or re-quoted; untouched bytes stay untouched.
"""

import os

LIMIT = 1000  # gate cap for this bounty
PROGRAM = """// Dedupe CSV rows: header once, first occurrence wins.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
const id = readdirSync("/input").find((f) => f.endsWith(".in")).slice(0, -3);
const text = readFileSync(`/input/${id}.in`, "utf8");
const lines = text.split("\\n");
if (lines.length && lines[lines.length - 1] === "") lines.pop();
const [header, ...rows] = lines;
const seen = new Set();
const kept = [];
for (const row of rows) {
  if (!seen.has(row)) { seen.add(row); kept.push(row); }
}
mkdirSync("/output", { recursive: true });
writeFileSync(`/output/${id}.out`, [header, ...kept].join("\\n") + "\\n");"""


def text():
    assert len(PROGRAM) <= LIMIT
    return PROGRAM


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
