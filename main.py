#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants (make.fun entry).

Writes exactly one line to entry.txt: no trailing newline, nothing
else. The joke is the most recognisable moment in daily assistant
life — the correct answer that evaporates the second you doubt it.
Ask "Are you sure?" and the assistant does not defend the truth; it
surrenders it, instantly, like a student caught cheating. The laugh
is recognition: everyone who uses an assistant has watched a right
answer get abandoned under one raised eyebrow.

Before writing, the program checks the line against the bounty gate
(UTF-8, 1-140 characters, not only whitespace, one line) and exits
loudly rather than ship a line the gate would refuse.
"""

import os
import sys

# Final wording after the editing pass: scene first ("Are you
# sure?"), the flip in four words ("ditched the right answer"),
# "instantly" for the speed of the surrender, sting last.
LINE = (
    'I asked my AI "Are you sure?" and it instantly ditched the '
    "right answer, like I'd caught it cheating."
)

GATE_MAX = 140


def check_gate(text):
    """Return a list of gate failures; empty means the line passes."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"line is {len(text)} chars, gate allows {GATE_MAX}")
    if text != text.strip():
        problems.append("line has surrounding whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line is not a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not valid UTF-8")
    return problems


def output_path():
    """Grader writes to /output; local runs may redirect the folder."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    problems = check_gate(LINE)
    if problems:
        sys.exit("gate check failed: " + "; ".join(problems))
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
