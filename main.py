#!/usr/bin/env python3
"""Write the doomsday prediction entry to /output/entry.txt.

The entry is one line: the day the world ends, and a short funny reason.
This script validates the line, writes it out, then reads it back and
refuses to exit cleanly unless the bytes on disk match exactly.
"""

import os
import sys

# The prediction. One line, 90 characters, no trailing newline in the file.
PREDICTION = "February 29, 2028: the world ends when leap day files for overtime and reality clocks out."

MIN_LENGTH = 1
MAX_LENGTH = 200
FILENAME = "entry.txt"


def pick_output_dir() -> str:
    """Output directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def find_bad_characters(text: str) -> list[str]:
    """Return the control characters in the text, if any."""
    bad = []
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            bad.append(repr(ch))
    return bad


def names_a_year(text: str) -> bool:
    """True when the line names a four-digit year, so it commits to a date."""
    run = 0
    for ch in text:
        if ch.isdigit():
            run += 1
            if run == 4:
                return True
        else:
            run = 0
    return False


def check_prediction(text: str) -> list[str]:
    """Collect every problem with the prediction line; empty means it is fine."""
    problems = []
    if not isinstance(text, str):
        return ["prediction is not text"]
    if "\n" in text or "\r" in text:
        problems.append("prediction must be a single line")
    if not text.strip():
        problems.append("prediction must not be only whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        problems.append(
            f"prediction must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    bad = find_bad_characters(text)
    if bad:
        problems.append(f"prediction contains control characters: {', '.join(bad)}")
    if not names_a_year(text):
        problems.append("prediction must name a year (four digits)")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"prediction is not valid UTF-8 text: {exc}")
    return problems


def write_entry(directory: str, text: str) -> str:
    """Write the line to entry.txt and confirm the round trip is byte-identical."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, FILENAME)
    payload = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != payload:
        raise RuntimeError("round-trip check failed: file bytes differ from the text")
    if len(stored) != len(payload):
        raise RuntimeError(
            f"round-trip check failed: file is {len(stored)} bytes, "
            f"expected {len(payload)}"
        )
    decoded = stored.decode("utf-8")
    if decoded != text:
        raise RuntimeError("round-trip check failed: decoded text differs")
    return path


def main() -> int:
    problems = check_prediction(PREDICTION)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    directory = pick_output_dir()
    try:
        path = write_entry(directory, PREDICTION)
    except (OSError, RuntimeError) as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(PREDICTION)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
