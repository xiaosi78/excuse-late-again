#!/usr/bin/env python3
"""Write a one-line excuse for being late to work to entry.txt.

The excuse is self-incriminating evidence, not an alibi: the alarm
worked, the snoozes are counted, and the sleep app's polite label
is the third-party witness that convicts the speaker.
"""

import os

LINE = (
    "My 6:30 alarm rang on time; I snoozed it 11 times until 7:39, "
    "and my sleep app politely logged all 11 as 'intentional rest.'"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, "entry must be at most 160 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
