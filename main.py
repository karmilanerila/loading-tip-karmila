#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life.

The whole entry is a single sentence: bulk-buying to save money quietly
turns every later meal into a defence of that one past decision.
"""

import os

TIP = (
    "Tip: you bought the big rice bag to save money, so now every meal "
    "must justify a decision from March."
)


def output_path():
    """Return where the entry text belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_tip(text):
    """Guard the brief locally: one sentence, at most 25 words, 160 chars."""
    words = text.split()
    if not 1 <= len(text) <= 160:
        raise ValueError("tip must be 1-160 characters")
    if len(words) > 25:
        raise ValueError("tip must be at most 25 words")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("tip must be a single sentence")
    return text


def main():
    check_tip(TIP)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    data = (TIP + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
