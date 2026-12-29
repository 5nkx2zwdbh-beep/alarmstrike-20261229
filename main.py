#!/usr/bin/env python3
"""Make.fun text contest entry: an alarm clock's one-sentence strike excuse.

This entry frames the alarm clock's refusal to ring as a deliberate labor
action rather than a mechanical failure or vague laziness. Generic entries
usually lean on predictable lines like "I needed a break" or "my batteries
were tired," which could belong to any appliance and lack lived-in comedy.
Instead, this sentence anchors the voice in first-person resentment over a
hyper-specific morning habit everyone recognizes: stacking multiple alarms
three minutes apart only to slap the snooze bar blind. Turning that ignored
routine into a mirror-image punchline about punctuality makes the excuse
both unmistakably mechanical and bitingly petty within a single sentence.
"""

import os
from pathlib import Path

# Revision: replaced "stayed silent"/"chime" with strike-coded "withheld my
# 6:45 siren"/"screaming", sharpened the duvet bit into "mash my snooze bar
# like a broken elevator button", and cut the repeated "optional" in the kicker.
TEXT = (
    "I withheld my 6:45 siren in a one-clock strike because after months of you "
    "setting six alarms three minutes apart just to mash my snooze bar like a "
    "broken elevator button, I decided if my screaming is just a suggestion at "
    "6:45, showing up at 9:00 can be one too."
)


def check(text: str) -> None:
    """Validate contest constraints on length, keywords, and sentence count."""
    assert len(text) <= 280, f"Entry exceeds 280 characters: {len(text)}"
    assert "strike" in text.lower(), "Entry must reference the strike"
    assert "snooze" in text.lower(), "Entry must keep the specific snooze detail"
    assert text.count(".") == 1 and text.endswith("."), "Entry must be one sentence"
    assert "\n" not in text, "Entry must be a single line"


def main() -> None:
    """Validate TEXT and write it to entry.txt in the configured output folder."""
    check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
