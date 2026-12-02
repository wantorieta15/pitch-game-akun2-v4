#!/usr/bin/env python3
"""Pitch a Game in One Line -- Akun 2 v4.

One-line entry for @wantorieta15: "Understudy", where you play the
backup hero -- every time the real hero dies, you inherit his debts,
his ex, and his boss fight. Pure standard library; no network, no
dependencies, nothing read from outside this file.
"""

import hashlib
import os
import sys
from pathlib import Path

# The pitch: a title, the role you play, the trigger, and the three
# things you inherit. The dash is the em-dash character U+2014.
GAME_TITLE = "Understudy"
ROLE = "you play the backup hero"
TRIGGER = "every time the real hero dies, you inherit"
INHERITANCE = ("his debts", "his ex", "his boss fight")
DASH = "\u2014"

WANT_CHARS = 120
WANT_SHA256 = "44b072085b5ae5e133bd55ecbe285c5539510555f074932f3535515fd1557dde"
TOP_CHARS = 140
OUT_FILE = "entry.txt"
OUT_FALLBACK = "/output"
OUT_PERMS = 0o644


def list_inheritance(items):
    """Render 'a, b, and c' from the inherited items."""
    if len(items) != 3:
        raise ValueError("inheritance must list exactly three things")
    first, second, third = items
    return first + ", " + second + ", and " + third


def pitch_line():
    """Assemble the full one-line pitch."""
    goods = list_inheritance(INHERITANCE)
    return GAME_TITLE + ": " + ROLE + " " + DASH + " " + TRIGGER + " " + goods + "."


def check(line):
    """Validate the line against the gate and the pinned digest."""
    if line != line.strip():
        raise ValueError("entry has leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not (1 <= len(line) <= TOP_CHARS):
        raise ValueError("entry outside the 1-140 gate")
    if len(line) != WANT_CHARS:
        raise ValueError("entry is %d chars, expected %d" % (len(line), WANT_CHARS))
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != WANT_SHA256:
        raise ValueError("entry digest mismatch: %s" % digest)
    return line


def deliver(line):
    """Write the line plus trailing newline, directly, mode 0644."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or OUT_FALLBACK)
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / OUT_FILE
    with open(dest, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(line + "\n")
    os.chmod(dest, OUT_PERMS)
    return dest


def main():
    line = check(pitch_line())
    dest = deliver(line)
    sys.stdout.write("wrote %s (%d chars)\n" % (dest, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
