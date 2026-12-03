#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction entry.

Writes one single-line doomsday prediction to ``entry.txt`` in the
output directory: ``/output`` on the grader, or ``$MAKEFUN_OUTPUT_DIR``
when set (handy for a local run).
"""

import os
import sys
from pathlib import Path

PREDICTION = "February 29, 2028: the world ends when leap day files for overtime and reality clocks out."

MAX_CHARS = 200


def check_prediction(text: str) -> None:
    """Fail fast if the prediction would not pass the bounty gate."""
    if not text or text != text.strip():
        raise ValueError("prediction must be non-empty with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("prediction must not contain control characters")
    # The gate reads UTF-8: make sure the line encodes cleanly before writing.
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(f"prediction is {len(text)} characters, over the {MAX_CHARS} limit")


def resolve_output_dir() -> Path:
    """Pick where entry.txt goes: env override first, /output otherwise."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> int:
    try:
        check_prediction(PREDICTION)
    except ValueError as exc:
        print(f"invalid prediction: {exc}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"cannot create output directory {out_dir}: {exc}", file=sys.stderr)
        return 1
    target = out_dir / "entry.txt"
    target.write_text(PREDICTION, encoding="utf-8")
    # Read it back: what the judge sees must be byte-identical to PREDICTION.
    if target.read_bytes() != PREDICTION.encode("utf-8"):
        print("written entry.txt does not match the prediction", file=sys.stderr)
        return 1
    print(f"wrote {len(PREDICTION)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
