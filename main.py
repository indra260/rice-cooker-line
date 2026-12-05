#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Entry for the make.fun competition
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

Writes one line (1-140 characters) to /output/entry.txt: what the
rice cooker would finally say after years on the counter watching
its person. It turns on one small, specific detail the machine
really would have noticed night after night, and saves its turn for
the last few words. Deterministic: no network, no randomness, no
clock, no environment reads — the same bytes on every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "Every night you scrape the burnt bottom and call it the best "
    "part. I burn it on purpose now. It is the only compliment I "
    "ever get."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    if text.strip() != text or "\n" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read-back self-check: what landed on disk must be exactly ENTRY.
    with open(path, "rb") as f:
        if f.read() != data:
            print("read-back mismatch on entry.txt", file=sys.stderr)
            return 1
    print(f"wrote {path}: {len(text)} chars, {len(data)} bytes")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
