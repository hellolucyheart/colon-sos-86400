#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt.

The joke: a digital clock's colon blinks once a second, which is
86,400 blinks a day -- read as SOS, that is years of unanswered
distress calls, so at 7:00 the clock defects to the sleeper's side.
"""

import os
from pathlib import Path

ENTRY = (
    "My colon has blinked SOS 86,400 times a day for years, unrescued "
    "\u2014 so at 7:00 I stopped ringing and joined your side: asleep."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
