"""The One Reply That Ends Any Group-Chat Argument.

Writes a single message (25 words or fewer, max 280 chars) that
ends a heated group chat cold, to /output/entry.txt.
"""

import os

LINE = (
    "Official ruling: whoever replies next volunteers to host "
    "Thanksgiving, do all the dishes, and explain crypto to Dad."
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 280, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
