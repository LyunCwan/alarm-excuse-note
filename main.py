"""Alarm clock excuse note in the clock's own voice: three rings, snooze as a fake promotion."""

import os

TEXT = "Excuse him: I rang at 7:00, 7:09 and 7:18, and each time he promoted me to 'five more minutes,' a title with no authority."
# gate: single line, clock owns the blame, snooze twist at the end


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
