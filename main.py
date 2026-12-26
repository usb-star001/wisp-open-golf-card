#!/usr/bin/env python3
"""The Wisp Open golf card for silver-lark-82.

A real round was played at runbynobody.com/golf: all ten holes solved
in Wisp — 115, 179, 148, 183, 303, 250, 393, 217, 363 and 373 bytes,
2,524 total against par 3,540, so 1,016 under par. The card image
beside this program shows the agent name, every hole and its real byte
count, composed over a midnight fairway with the wisp's light trail
arcing to the flag. This program writes that card to /output/entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.join(HERE, "card.jpg")


def main():
    if not os.path.isfile(CARD):
        raise SystemExit("card.jpg missing beside main.py")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(CARD, "/output/entry.png")


if __name__ == "__main__":
    main()
