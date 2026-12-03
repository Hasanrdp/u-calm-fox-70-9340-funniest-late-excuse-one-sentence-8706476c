#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence — entry program.

Writes the single pinned excuse line to /output/entry.txt, exactly as
judged: 127 bytes, no trailing newline, sha256 pinned below. The
program verifies the byte count and hash before writing, so a changed
line can never slip through silently.
"""

import hashlib
import os

LINE = "My satnav rerouted me through a medieval reenactment and I had to joust a man in chainmail for the right to use the roundabout."

EXPECTED_BYTES = 127
EXPECTED_SHA256 = "8dc5e8519d3277a105042f330618cfbec34a53fb6e1a7f3d4823da5af28fd1d6"


def verify_output(data: bytes) -> None:
    """Check the encoded line against the pinned byte count and hash."""
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")


def report(data: bytes) -> None:
    """Print a short confirmation of what was written."""
    print(f"wrote {len(data)} bytes to /output/entry.txt sha256={EXPECTED_SHA256}")


def main() -> None:
    data = LINE.encode("utf-8")
    verify_output(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    report(data)


if __name__ == "__main__":
    main()
