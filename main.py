#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send - entry for @arif-hen on make.fun.

Writes the one line (max 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib-only, no network, no secrets.
"""
import os

LINE = (
    "The 2 p.m. 'quick sync' cost the team two hours and a deadline. "
    "I don't need a raise as much as I need you to write one sentence "
    "before inviting nine people to align on it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert len(LINE) <= 200, "entry line exceeds 200 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
