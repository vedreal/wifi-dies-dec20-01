"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes the single-sentence entry to /output/entry.txt. Standard library
only, no network, no input.
"""

import os

LINE = (
    "When the Wi-Fi dies, we break out Monopoly and spend the evening "
    "arguing about rules nobody can look up, which turns out to be the "
    "real game."
)


def check(line: str) -> None:
    # Gate: 1 to 240 characters, not only white space. Judge limits: one
    # sentence, no links, no account names, no personal details, no file
    # references. The line carries none of those by construction.
    assert 1 <= len(line) <= 240, len(line)
    assert line.strip() == line and line.endswith(".")
    assert line.count(".") == 1, "must stay a single sentence"
    assert "http" not in line and "@" not in line and "/" not in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
