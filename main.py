#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula, a make.fun bounty entry.

Writes one reusable fill-in subject-line formula plus one filled
example to entry.txt in the output directory.

Gate from the kit RULES: UTF-8 text of 1 to 280 characters, not only
whitespace; the task itself asks for under 40 words in total.
Standard library only, no network, no folder deletion.
"""

import os

# Four slots only, so a cold-outreach team can refill this in seconds
# for another recipient, another offer, and another sender:
#   [Name]               the busy stranger, greeted like a person
#   [measurable result]  a number, not vague praise or a big claim
#   [company]            proof the line was written for them
#   [obstacle]           the friction they fear, removed up front
# The filled example follows the formula slot for slot, word for word,
# so a reader can see exactly how each bracket is meant to be filled.
FORMULA = (
    "Formula: [Name], [measurable result] for [company]"
    " \u2014 no [obstacle]?"
)
EXAMPLE_SUBJECT = (
    "Maya, 23% fewer no-shows for Bright Dental"
    " \u2014 no new software?"
)
EXAMPLE = "Example: " + EXAMPLE_SUBJECT

# Length and spam guardrails, kept inside the word budget: a subject
# line a phone inbox can show whole, and none of the tricks that read
# as spam before the email is even opened.
RULE = "Max 65 characters; no hype, shouting caps, or fake Re:"

BLOCKS = [FORMULA, EXAMPLE, RULE]

# Words that make a cold subject line read as spam on sight. The
# filled example must never contain any of them.
SPAM_WORDS = ["free!!!", "act now", "guaranteed", "100% free", "winner"]


def build_entry():
    """Join the blocks; the whole entry must stay inside the gate."""
    return "\n".join(BLOCKS)


def check_entry(text):
    """Fail loudly rather than write an entry outside the RULES."""
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    words = len(text.split())
    assert words < 40, f"entry is {words} words, task asks under 40"
    assert len(EXAMPLE_SUBJECT) <= 65, "example subject is too long"
    lowered = EXAMPLE_SUBJECT.lower()
    for word in SPAM_WORDS:
        assert word not in lowered, f"spam word in example: {word}"
    # Every formula slot is filled in the example: no bracket survives.
    assert "[" not in EXAMPLE_SUBJECT and "]" not in EXAMPLE_SUBJECT


def main():
    text = build_entry()
    check_entry(text)
    # INPUT_DIR is accepted for harness symmetry; this entry needs no
    # input files, so a missing input folder is never an error.
    _input_dir = os.environ.get("INPUT_DIR") or "/input"
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
