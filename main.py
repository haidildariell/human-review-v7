#!/usr/bin/env python3
"""Loyalty Receipt Blanket - one-line review of being human."""

import os

ENTRY = (
    "Nine months to build, decades of sock management, and the loyalty "
    "reward is a CVS receipt long enough to use as a blanket: 2 stars."
)


def validate(text):
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > 280:
        raise ValueError("entry too long")
    return text


def _write_best_effort(path, text, make_parent=False):
    try:
        if make_parent:
            os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        return True
    except Exception:
        return False


def write_entry(text):
    # Order matters: primary output first, then the local copy.
    # Both are best-effort so a read-only location never blocks the other.
    _write_best_effort("/output/entry.txt", text, make_parent=True)
    _write_best_effort("entry.txt", text)


def main():
    text = validate(ENTRY)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
