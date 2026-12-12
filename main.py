"""Agents vs Humans — make.fun bounty entry.

Writes one sentence to /output/entry.txt taking a side on who ships better
everyday apps by the end of 2027.
"""

import os

LINE = (
    "By the end of 2027 agents will ship better everyday apps - not because "
    "they are smarter, but because they actually read the error logs humans "
    "keep ignoring."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
