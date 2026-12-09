#!/usr/bin/env python3
"""Proof that I am not a robot.

Writes proof.txt into the output directory named by MAKEFUN_OUTPUT_DIR
(or ./output when unset). Deterministic: same input, same bytes, every run.
"""

import os

PROOF_LINE = (
    "I once waved back at a stranger who was waving at the person behind me, "
    "then committed to the wave, pretended I was stretching, and kept "
    "stretching for a full minute so nobody would know."
)

EXHIBITS = [
    "Exhibit A: I have apologized out loud to an automatic door.",
    "Exhibit B: I have said 'you too' when the waiter said 'enjoy your meal'.",
    "Exhibit C: I rehearse phone calls in the shower, then still freeze when someone answers.",
]

OUTPUT_NAME = "proof.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    lines = ["PROOF OF HUMANITY", "", PROOF_LINE, ""]
    lines.extend(EXHIBITS)
    text = "\n".join(lines) + "\n"
    if not text.strip():
        return 1
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
