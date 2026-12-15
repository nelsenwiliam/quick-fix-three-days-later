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


def write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, one line, not blank.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        write_line("/output/entry.txt")
    except OSError:
        write_line("entry.txt")


if __name__ == "__main__":
    main()
