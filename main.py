#!/usr/bin/env python3
"""Three-word outage alert: the escape hatch is also on fire.

Rejected stock angles: 'Prod Is Down', deploy broke prod because
it was a Tuesday, the pager going off again, and DNS did it.
The brief's own examples cover the Tuesday and pager jokes, and
in a field over a thousand alerts the plain statement of outage
is the median entry, not the winner.

Chosen angle is the second-order incident every on-call engineer
dreads more than the outage itself: the rollback, the one safe
move, does not work either. 'Rollback Also Broken' is a complete
story in three words: something broke, the team reached for the
known-good version, and the known-good version is gone. The
parenthetical gives that version a biography instead of a stack
trace: it retired in March and left no forwarding address, so
the safe release is treated like a former employee who moved
away without telling anyone. March makes the neglect measurable;
nobody checked on the escape hatch for months.

Audit: the alert is exactly three words, followed by one brief
parenthetical reason, one line, no brands and no profanity.
Length is validated in code against the 140-character gate from
the kit rules before anything is written.
"""

import sys

ENTRY = (
    "Rollback Also Broken (the safe version retired in March "
    "and left no forwarding address)"
)
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit.

    The brief also fixes the form: exactly three alert words
    before the parenthetical reason, so that is checked too.
    """
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    alert, sep, reason = text.partition(" (")
    if len(alert.split()) != 3 or not sep or not reason.endswith(")"):
        raise ValueError(f"form fail: {text!r}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
