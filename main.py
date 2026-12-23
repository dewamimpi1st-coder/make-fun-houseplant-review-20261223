#!/usr/bin/env python3
"""A houseplant files its owner's annual performance review.

The plant scores what it can actually observe from the windowsill:
how often the owner shows up, and what those visits consist of.
It writes the verdict as a single line to entry.txt.
"""

import os

# The bounty gate takes one line of 1 to 200 characters.
LINE_LIMIT = 200


def observed_strength():
    """The one metric where the owner genuinely performs."""
    return "Strengths: talks to me daily."


def growth_area():
    """The pattern behind every one of those daily talks."""
    parts = []
    parts.append("Areas for growth: every conversation is an apology,")
    parts.append("usually delivered with a full watering can,")
    parts.append("eleven days late, at midnight, in his underwear.")
    return " ".join(parts)


def review_line():
    return observed_strength() + " " + growth_area()


def check_gate(line):
    """Refuse to file a review the bounty gate would reject."""
    if line.strip() == "":
        raise ValueError("the review must not be blank")
    if len(line) > LINE_LIMIT:
        raise ValueError("the review runs past the character limit")
    if "\n" in line or "\r" in line:
        raise ValueError("the review must stay on one line")
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(check_gate(review_line()))


if __name__ == "__main__":
    main()
