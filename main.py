#!/usr/bin/env python3
"""The Moon's review of Earth, in one line.

The committed line lives in ``line.txt`` beside this script. Running
this program copies it byte for byte into
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output`` when the variable is
unset). Before writing it checks the line against the competition's
gate: exactly one line, not blank, 1 to 140 UTF-8 characters. Standard
library only; no network, no clock, no randomness, so two runs over
the same files give byte-identical output.
"""

import os
import sys

MAX_CHARS = 140


def fail(message):
    """Print an error and stop with a nonzero status."""
    print("error: %s" % message, file=sys.stderr)
    raise SystemExit(1)


def load_line(path):
    """Return the single line stored in ``path``, without its newline."""
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail("cannot read line file: %s" % exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("line file is not valid UTF-8: %s" % exc)
    return text[:-1] if text.endswith("\n") else text


def validate(line):
    """Stop unless ``line`` is one non-blank line within the gate."""
    if "\n" in line or "\r" in line:
        fail("entry must be exactly one line")
    if not line.strip():
        fail("entry must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        fail("entry must be 1-%d characters, got %d"
             % (MAX_CHARS, len(line)))


def write_entry(line, out_dir):
    """Write ``line`` to ``entry.txt`` under ``out_dir``, then verify it."""
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output dir: %s" % exc)
    target = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    try:
        with open(target, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        fail("cannot write entry: %s" % exc)
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail("cannot read back entry: %s" % exc)
    if written != data:
        fail("entry.txt bytes differ from the line")
    return target


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    line = load_line(os.path.join(here, "line.txt"))
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = write_entry(line, out_dir)
    print("wrote %d-character line to %s" % (len(line), target))


if __name__ == "__main__":
    main()
