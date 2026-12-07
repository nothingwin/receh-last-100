"""Entry for make.fun 'What You'd Do With Your Last $100'.

Writes one line to /output/entry.txt saying exactly what the last $100
buys and why: the bike a daughter has circled in a shop window every
day since June — because being broke is temporary, but being eight is
not. Gate: UTF-8, 1 to 280 characters.
"""

import os

LINE = (
    "My last $100 buys my daughter the bike she has circled in the "
    "shop window every day since June \u2014 being broke is temporary; "
    "being eight is not."
)
# The contest gate refuses anything outside 1..280 characters.
assert 1 <= len(LINE) <= 280, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
