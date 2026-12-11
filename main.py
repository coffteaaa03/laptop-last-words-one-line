"""Write the entry line to /output/entry.txt (91 characters, gate 1-120)."""

import os

ENTRY = "At 1% and flickering, I take your 2 a.m. searches with me, Dave—all 11,438. You're welcome."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
