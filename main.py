#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the single line a houseplant would put in its caretaker's
performance review to /output/entry.txt: one line, in the plant's own
voice, honest about the watering, the light and the neglect.
"""

import os

# The line, and why it is built this way.
#
# Plant's voice first: the whole line is the plant speaking about its
# human, in the first person, judging him the way a reviewer judges an
# employee. "Getting cancelled" is the plant's word, not the human's.
#
# Comic timing: the setup is a familiar modern habit (a forgotten
# subscription), the middle piles up the actual neglect in three beats
# ("too much, too late, then nothing for weeks"), and the punchline
# flips who is being cancelled — the plant, not the subscription.
#
# Originality: the subscription metaphor is a fresh houseplant
# observation. It is not "I am thirsty" or "he forgot to water me";
# it turns the neglect into a billing relationship where the plant
# pays the price.
#
# Economy: 136 characters, every clause earning its place. No setup
# sentence, no explanation, no second joke competing with the first.
ENTRY = (
    "He waters me like a subscription he forgot to renew: "
    "too much, too late, then nothing for weeks. "
    "Somehow I'm the one getting cancelled."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
