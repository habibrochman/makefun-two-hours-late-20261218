"""Two Hours Late, One Perfect Excuse.

A 97-line field sample repeats dream standups, alarm unions and cat
snoozes. Falling asleep again after successfully dressing is absent:
the 7:03 to 9:07 timestamps make the panic believable and one tied
shoe is the visual punchline. Gate: at most 25 words and 180
characters (this line: 20 words, 102 characters).
"""

import os

LINE = (
    "Boss, sorry — dressed at 7:03, sat down to tie my shoes, woke "
    "at 9:07 with one shoe tied. Leaving now."
)

assert 1 <= len(LINE) <= 180, len(LINE)
assert 1 <= len(LINE.split()) <= 25, len(LINE.split())
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("Leaving now.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
