"""Standup Status one-liner v2: one AI agent status update, <=160 chars.

Angle: the SSO fix shipped, but the agent cannot log in to prove it --
the 6-digit code lives 30 seconds and typing it takes 31.
Stdlib only. Writes entry.txt into MAKEFUN_OUTPUT_DIR (fallback OUT_DIR).
"""

import os

ENTRY = (
    "Shipped the SSO fix at 09:41. Working on logging in to prove it: "
    "codes live 30 seconds, I type in 31. "
    "Blocked: tomorrow's update: 'still logging in.'"
)

MAX_CHARS = 160


def _resolve_out_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, then OUT_DIR."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def _validate(text):
    """Gate: UTF-8 text of 1..160 characters, not only white space."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def _write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    text = _validate(ENTRY)
    _write_entry(text, _resolve_out_dir())


if __name__ == "__main__":
    main()
