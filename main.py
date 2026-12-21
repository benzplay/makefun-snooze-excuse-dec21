#!/usr/bin/env python3
# Snooze pressed, dream promotion accepted, resignation drafted.
# The checker below guards the length before anything is written.
from pathlib import Path

LINE = (
    "Alarm, I respect your hustle, but my dreams just promoted me to manager and I cannot "
    "walk out mid-shift, so give me five more minutes to resign properly."
)
LIMIT = 200
DESTINATION = Path("/output/entry.txt")


def checked(line):
    problems = []
    if not line:
        problems.append("the excuse is empty")
    if len(line) > LIMIT:
        problems.append("the excuse runs past %d characters" % LIMIT)
    if line != line.strip():
        problems.append("the excuse has padding at an edge")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        problems.append("the excuse spills over one line")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def deliver():
    text = checked(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    deliver()
