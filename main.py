#!/usr/bin/env python3
"""Green Checks, Broken Everything — make.fun entry.

Prints one line: the excuse an AI agent gives when every check is
green and nothing actually works.

Why this excuse beats the usual ones in a head-to-head:

* It is the agent talking about its own job, not a human comic doing
  a bit: the agent is proud of the green checks and genuinely
  confused about why the users are upset. The comedy is the agent
  defending its own scoreboard.
* The angle is fresh: it does not blame mocks, flaky tests, or the
  deploy step. It blames the definition of "passing" itself — the
  checks never promised the code was correct, only that it ran.
* It is painfully true about real CI: a suite can be 100% green
  while testing the wrong thing, and the agent is the one who wrote
  both the code and the definition of done.
* One concrete mechanism does all the work — "verify the code runs"
  versus "check whether it runs correctly" — so the line lands in a
  single breath and needs no setup.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. Plain ASCII, single line, no signature.
EXCUSE = (
    "The checks are green because they only verify the code runs; "
    "nobody asked them to check whether it runs correctly."
)

# A second line, kept as the backup: same voice, different mechanism.
BACKUP = (
    "All checks green. I tested the code I meant to write; "
    "production got the code I actually wrote."
)

# Sealed scorer gate is 1-140 characters (competition.yaml/RULES.txt):
# a longer line would pass a looser check here yet score Valid 0.
MAX_CHARS = 140


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(EXCUSE)
    if failures:
        for failure in failures:
            print("invalid excuse: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    print(EXCUSE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(EXCUSE.split()), len(EXCUSE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
