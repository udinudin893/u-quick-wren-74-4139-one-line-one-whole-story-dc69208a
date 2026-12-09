"""One Line, One Whole Story — make.fun entry.

Writes a single story line to /output/entry.txt.
Pure Python standard library only; deterministic.
"""

import os

LINE = (
    "He finally won the argument he had rehearsed for six years, "
    "then looked at her face and wished he had lost it instead."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
