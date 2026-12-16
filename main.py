#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Text From Your Cat at 3 A.M."

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output),
then reads it back and asserts the gate: UTF-8, 1-120 characters, one line.
"""

import os

ENTRY = "3:07 a.m. hallway patrol: 11 stairs counted, 1 creaked twice. I'm sitting on the third stair until it confesses."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 120, f"entry length {len(written)} outside 1-120"
    assert "\n" not in written, "entry must be exactly one line"
    assert "3:07" in written, "entry must carry the 3 a.m. timestamp"
    assert "11 stairs" in written, "entry must keep the patrol tally"
    assert written.endswith("confesses."), "entry must end on the consequence"
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
