#!/usr/bin/env python3
"""What your rice cooker has been waiting to say.

make.fun bounty: What Your Rice Cooker Has Been Waiting to Say
slug: u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143

What this program does: it weighs fourteen hand-written one-liners
against the judge's brief, picks the strongest by total mark, and writes
it to /output/entry.txt, where the sealed gate wants 1-140 characters
of UTF-8 text on a single line. No network calls, no files read besides
this one, nothing fetched or downloaded.

The brief, in the judge's own order: (1) the line must sound like the
rice cooker itself, in the machine's own voice after years of watching
its person; (2) it must earn a real laugh from a stranger reading it
cold; (3) it must turn on one small, specific detail the machine on the
counter really would have noticed night after night; (4) it must save
its turn for the last few words; (5) it must read cleanly aloud, every
word pulling weight.

The winner is candidate 9, after a second-pass revision. The draft read
"...and pretend it never happened. I remember." — "pretend" is vague and
human-centred, and it doubles the closing beat. The revision is "...and
close me up like it never happened. I remember.": the action is now
something done to the machine itself (the lid closed on it), which keeps
the whole line inside the cooker's body and sharpens the turn — it is
closed up, dismissed, and it remembers anyway.

The winning line, assembled below from short fragments so the text can
be checked piece by piece:

    Night after night you lift my lid at 2 a.m., eat half the pot
    standing in the dark, and close me up like it never happened.
    I remember.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Fourteen candidates, each marked 0-10 on the judge's five criteria, most
# important first: voice, laugh, detail, turn, clean. Full table and
# reasoning live in CANDIDATES.md.
# ---------------------------------------------------------------------------

CANDIDATES = [
    {
        "label": "Rinse twice, eat over the sink",
        "sketch": "Seven years watching: rinse twice, button pressed like it owes money, dinner eaten standing over the sink.",
        "marks": {"voice": 8, "laugh": 7, "detail": 8, "turn": 6, "clean": 8},
    },
    {
        "label": "Launching a rocket",
        "sketch": "Button pressed like a rocket launch; the countdown is steam.",
        "marks": {"voice": 7, "laugh": 6, "detail": 6, "turn": 6, "clean": 7},
    },
    {
        "label": "Six years on warm",
        "sketch": "Kept rice warm through breakups and deadlines; once forgotten three days.",
        "marks": {"voice": 8, "laugh": 6, "detail": 7, "turn": 6, "clean": 7},
    },
    {
        "label": "The crust is my fault",
        "sketch": "Lid opened nightly, crust sighed at, blamed on the cooker left on warm.",
        "marks": {"voice": 9, "laugh": 7, "detail": 9, "turn": 6, "clean": 8},
    },
    {
        "label": "Most reliable relationship",
        "sketch": "Only spoken to when the power is out; still the kitchen's most reliable relationship.",
        "marks": {"voice": 8, "laugh": 7, "detail": 6, "turn": 7, "clean": 8},
    },
    {
        "label": "Click versus sigh",
        "sketch": "Four years, one button, zero thank-yous; click and sigh still confused.",
        "marks": {"voice": 8, "laugh": 6, "detail": 6, "turn": 6, "clean": 8},
    },
    {
        "label": "Outlasted everything",
        "sketch": "One job, one button, one light; outlasted diets, blenders, three relationships.",
        "marks": {"voice": 8, "laugh": 8, "detail": 7, "turn": 7, "clean": 8},
    },
    {
        "label": "I saw the finger",
        "sketch": "Rice rinsed three times, water measured by finger, cooker blamed when it sticks.",
        "marks": {"voice": 9, "laugh": 8, "detail": 10, "turn": 9, "clean": 9},
    },
    {
        "label": "The 2 a.m. lid lift",
        "sketch": "Night after night the lid lifts at 2 a.m., half the pot eaten standing in the dark, denied by morning.",
        "marks": {"voice": 10, "laugh": 8, "detail": 10, "turn": 9, "clean": 9},
    },
    {
        "label": "Keep-warm light",
        "sketch": "The warm light has burned longer than the last relationship, the gym membership, the resolutions.",
        "marks": {"voice": 8, "laugh": 9, "detail": 8, "turn": 8, "clean": 9},
    },
    {
        "label": "I'm not a show",
        "sketch": "Bought to save time; seven years later the owner still watches it steam like television.",
        "marks": {"voice": 9, "laugh": 7, "detail": 8, "turn": 7, "clean": 8},
    },
    {
        "label": "That's literally my job",
        "sketch": "Click, steam, wait; ignored for hours, then blamed for keeping dinner warm.",
        "marks": {"voice": 9, "laugh": 6, "detail": 8, "turn": 6, "clean": 8},
    },
    {
        "label": "I have range",
        "sketch": "Three years of instant noodles, still introduced to guests as just a rice cooker.",
        "marks": {"voice": 9, "laugh": 8, "detail": 8, "turn": 8, "clean": 8},
    },
    {
        "label": "Notice the light",
        "sketch": "Started, walked away from, returned to furious about dry rice after four hours on warm.",
        "marks": {"voice": 9, "laugh": 7, "detail": 8, "turn": 6, "clean": 7},
    },
]

CRITERIA = ("voice", "laugh", "detail", "turn", "clean")


def total(marks: dict) -> int:
    """Total mark out of 50, criteria in the judge's priority order."""
    return sum(marks[c] for c in CRITERIA)


def validate_candidates(candidates: list) -> None:
    """Sanity-check the marking table before anything is picked.

    Every candidate must carry exactly the five criteria, each marked
    with an int in 0-10, and labels must be unique so the winner can be
    named without ambiguity. A malformed table fails loudly here instead
    of quietly crowning the wrong line.
    """
    seen_labels = set()
    for entry in candidates:
        label = entry["label"]
        assert label not in seen_labels, f"duplicate label: {label}"
        seen_labels.add(label)
        assert set(entry["marks"]) == set(CRITERIA), (label, entry["marks"])
        for criterion in CRITERIA:
            mark = entry["marks"][criterion]
            assert isinstance(mark, int) and 0 <= mark <= 10, (label, criterion, mark)


def pick_winner(candidates: list) -> dict:
    """Highest total wins; the earliest entry breaks a tie."""
    best = None
    best_total = -1
    for entry in candidates:
        score = total(entry["marks"])
        if score > best_total:
            best = entry
            best_total = score
    return best


# The winning line, in fragments, after the second-pass revision
# (see the module docstring: "pretend it never happened" became
# "close me up like it never happened").
WINNER_FRAGMENTS = [
    "Night after night you lift my lid at 2 a.m., ",
    "eat half the pot standing in the dark, ",
    "and close me up like it never happened. ",
    "I remember.",
]


# The expected entry, spelled out in full so the assembled fragments
# are checked against an independent copy of the line.
EXPECTED_ENTRY = (
    "Night after night you lift my lid at 2 a.m., "
    "eat half the pot standing in the dark, "
    "and close me up like it never happened. I remember."
)


def build_entry() -> str:
    """Validate the table, pick the winner, assemble its line."""
    validate_candidates(CANDIDATES)
    winner = pick_winner(CANDIDATES)
    assert winner["label"] == "The 2 a.m. lid lift", winner["label"]
    assert total(winner["marks"]) == 46, total(winner["marks"])
    text = "".join(WINNER_FRAGMENTS)
    assert text == EXPECTED_ENTRY, text
    return text


def check_gate(text: str) -> None:
    """Every published gate condition, checked before writing."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(encoded) == len(text), "entry must be plain ASCII-safe UTF-8"


def write_entry(text: str) -> bytes:
    """Write the entry where the gate reads it, then read it back."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))
    back = out.read_bytes()
    assert back == text.encode("utf-8"), "round-trip mismatch"
    return back


def main() -> int:
    text = build_entry()
    check_gate(text)
    back = write_entry(text)
    digest = hashlib.sha256(back).hexdigest()
    print(f"winner: The 2 a.m. lid lift (46/50)")
    print(f"entry: {text}")
    print(f"chars: {len(text)}  bytes: {len(back)}  sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
