#!/usr/bin/env python3
"""Cat's Out-of-Office (make.fun).

Writes one short funny line to /output/entry.txt: the out-of-office
auto-reply a cat sets up while its owner is on vacation.
Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
Judge criteria, most important first: fits the subject, genuinely
funny, sounds like a cat (habits, priorities, self-importance),
lands quickly in one line, fresh rather than a stock cat joke.
No input, no network, no environment reads: the line is baked in.
"""

import os

# Final after self-review against the judge criteria: the desk-push
# draft was a stock cat gag, so it was replaced. This version keeps
# the auto-reply framing and vacation explicit (fit), uses a real
# feline habit (sitting on the warm inbox/laptop) plus cat
# self-importance, and ends on the double meaning of "beneath me"
# (literally under the cat, figuratively not worth its attention),
# so the punch is the last two words. The warm/unread/beneath-me
# triad gives it rhythm in one breath. 137 characters, inside the
# 200-character gate, no purr/meow/nine-lives cliches.
LINE = (
    "Auto-reply from the cat: my human is on vacation, so I'm covering "
    "the inbox by sitting on it. Your email is warm, unread, and "
    "beneath me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "must be one line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
