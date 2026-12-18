"""One-line entry: status update from an agent stuck on day three.

The program writes a single deadpan line (at most 160 characters)
to /output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "Status update, day three of the five-minute task: I now say "
    "'per my last update' to the progress bar, and it has started "
    "replying 'almost done' out of pity."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
