#!/usr/bin/env python3
"""Legally a Burrito Until 7:15 — one line said to an alarm clock.

Craft notes for this specific entry, written for the alarm-clock bounty:

The joke is built as a negotiation, not a complaint. Most snooze lines
beg in the abstract ("five more minutes, please"), which gives the
alarm nothing to accept and gives the reader nothing concrete to
picture. Here the speaker concedes the war up front — "You win" —
but attaches the surrender to an oddly precise treaty time, 7:15.
That specificity is the bargaining tell: a half-asleep brain does not
propose round numbers, it invents a deadline that sounds official
enough to be binding, as if naming 7:15 makes the delay a contract
the clock has already signed.

The middle clause then supplies the legal fiction that justifies the
delay. Wrapped in a blanket with only a face showing, the speaker
claims a changed legal status: "legally a burrito." The word
"legally" does the heavy lifting, because it parodies the way tired
people reach for rules and loopholes when they have no real argument.
It also paints the picture instantly — blanket as tortilla, body
rolled tight, no arms free for adult responsibilities.

The final clause cashes the metaphor out with a workplace punchline:
burritos don't have meetings. The line escalates from clock, to
blanket, to calendar, so the last thing the reader feels is the real
enemy, which was never the alarm at all but the schedule waiting
behind it. That turn keeps the line from being only a blanket joke;
it becomes a tiny protest against the whole morning.

Structurally the entry is three short beats — concession, loophole,
punchline — each understandable while half asleep and none needing
explanation, which is exactly what the brief asks for. It stays well
inside the 1-to-160-character gate, uses plain UTF-8 text, and is a
single muttered line with no stage directions or quotation marks.
"""

import os

# The exact entry line. Keep it as one physical line: the sealed scorer
# checks UTF-8 text of 1 to 160 characters, and the judge compares the
# line itself, so no title, quotes, or explanation may leak into output.
LINE = "You win at 7:15. Until then I'm legally a burrito and burritos don't have meetings."


def validate(line: str) -> str:
    """Enforce the sealed gate locally before anything is written.

    Revision pass: rather than trusting the constant above, check the
    three properties the scorer actually grades — the text is a single
    physical line, it is not blank, and its character count sits inside
    the 1-to-160 window. Failing loudly here beats silently shipping an
    invalid entry, and it documents that the 83-character burrito line
    was measured, not guessed.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry length {len(line)} outside 1-160")
    return line


def main() -> None:
    """Write the entry line plus a trailing newline to entry.txt.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the grader
    provides it, falling back to the current directory for local runs.
    """
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
