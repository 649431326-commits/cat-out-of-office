"""Cat's Out-of-Office entry.

Writes one short funny line to /output/entry.txt: the out-of-office
auto-reply a cat sets up while its owner is away on vacation.
The gate allows 1 to 200 characters of UTF-8 text.
"""

import os

LINE = (
    "Out of office: my servant is on vacation, so as acting manager "
    "I'll ignore this inbox from his chair, knock anything urgent "
    "onto the floor, and reply when the sunbeam moves."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
