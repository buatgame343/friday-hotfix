"""Friday 5 PM Hotfix — make.fun entry.

Writes the one-line commit message to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY_LINE = "hotfix: revert Friday 5pm deploy that took down 214 checkout pages; we are all going home now."


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # The entry is exactly one line: a real git commit subject.
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not ENTRY_LINE.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    # Brief check: it must name what broke ("took down") and the fix
    # ("revert"), and stay a plausible commit subject (<= 100 chars).
    lowered = ENTRY_LINE.lower()
    for required in ("revert", "took down"):
        if required not in lowered:
            print(f"error: entry must name the fix and what broke ({required!r} missing)",
                  file=sys.stderr)
            return 1
    if len(ENTRY_LINE) > 100:
        print("error: entry exceeds 100 chars for a commit subject", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

    # Round-trip check: what we wrote must read back byte-identical.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read().rstrip("\n") != ENTRY_LINE:
            print("error: round-trip mismatch", file=sys.stderr)
            return 1

    print(f"wrote {out_path} ({len(ENTRY_LINE)} chars, input dir: {input_dir})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
