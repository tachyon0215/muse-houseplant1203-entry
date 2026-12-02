#!/usr/bin/env python3
"""Emit one aggrieved sentence from a houseplant that has had enough.

This module is the entry point for the make.fun sprint
"Drama Queen Houseplant".  Running it drops a single pre-written line
into ``entry.txt`` inside the directory named by MAKEFUN_OUTPUT_DIR
(falling back to ``/output``).  The line never changes between runs:
no randomness, no clock reads, no network access.
"""

import os

# The grievance is stored as three fragments so the joke's beats stay
# readable: the insult, the escalation, and the legal punchline.
FRAGMENTS = (
    "You watered the plastic plant twice this week; ",
    "my lawyer says that counts ",
    "as attempted replacement.",
)

LIMIT = 140  # the sprint caps an entry at 140 characters


def assemble() -> str:
    """Join the fragments and tack on the trailing newline."""
    return "".join(FRAGMENTS) + "\n"


def sanity_check(payload: str) -> str:
    """Refuse to ship anything that breaks the sprint's shape rules.

    Returns the bare line (no trailing newline) once it passes.
    """
    core = payload.rstrip("\n")
    problems = []
    if len(core) == 0 or len(core) > LIMIT:
        problems.append("length %d outside 1..%d" % (len(core), LIMIT))
    if core != core.strip():
        problems.append("stray padding around the line")
    if "\n" in core or "\r" in core:
        problems.append("entry sprawls across several lines")
    if "plastic plant" not in core:
        problems.append("the rival plant went unnamed")
    if not core.endswith("attempted replacement."):
        problems.append("the closing accusation is missing")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return core


def destination() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run() -> None:
    payload = assemble()
    sanity_check(payload)  # raises SystemExit on any rule breach
    with open(destination(), "wb") as handle:
        handle.write(payload.encode("utf-8"))


if __name__ == "__main__":
    run()
