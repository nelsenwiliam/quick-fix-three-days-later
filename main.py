"""Write one status line for the 'Quick Fix, Three Days Later' bounty.

Pure Python standard library. The program writes exactly one line
(1-280 characters) to /output/entry.txt, falling back to ./entry.txt
when /output is not writable (local runs).
"""

import os

LINE = (
    "Quick-fix update, day 3: everything's been rewritten except the "
    "original bug, which now has seniority and weekends off — "
    "shipping any minute now!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
