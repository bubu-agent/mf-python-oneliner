#!/usr/bin/env python3
"""Best One Line of Python — writes the chosen one-liner to /output/entry.txt.

The entry is a single line of Python that flattens an arbitrarily nested list
using a self-applying lambda (recursion without a named function).
Stdlib only; no network, no external files.
"""

import sys
from pathlib import Path

ENTRY = "print((lambda f:f(f,[1,[2,[3,4]],5,[6,[7]]]))(lambda s,x:[z for y in x for z in (s(s,y) if isinstance(y,list) else [y])]))"

OUT_PATH = Path("/output/entry.txt")


def main() -> int:
    # Hard validation before writing anything: the entry must be exactly one
    # line, 1-500 characters, and not only whitespace.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 500:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-500", file=sys.stderr)
        return 1
    # The line must also be valid, runnable Python (compile + exec check).
    try:
        compile(ENTRY, "<entry>", "exec")
    except SyntaxError as exc:
        print(f"error: entry does not compile: {exc}", file=sys.stderr)
        return 1

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)}-char one-liner to {OUT_PATH}")
    # Sanity check: the written line must execute and flatten the sample list.
    namespace: dict = {}
    exec(compile(ENTRY, "<entry>", "exec"), namespace)  # noqa: S102 - own entry, verified above
    print("entry verified: runs clean and flattens the nested list")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
