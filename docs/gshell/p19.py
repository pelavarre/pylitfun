#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p19.py

Ask Google Cloud Shell what takes a circle off a Row's count for a leap, after p18.py showed that
a Space written over a circle does not. Each Row writes a circle at Column 43, does one thing to
it, and then leaps with CUP 51. A letter at H says the Row still counts 1 circle, at I says it
counts 0, and at G says it counts 2. Read the letter's Column against the A..P ruler that starts
at Column 43.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001F7E0"


def w(text: str) -> None:
    os.write(1, text.encode())


def at(y: int, x: int) -> str:
    return f"\033[{y};{x}H"


w("\033[2J\033[H" + "1234567890" * 6 + " P19")

w(at(3, 43) + o + at(3, 44) + o + at(3, 51) + "a")
w(at(4, 43) + o + at(4, 44) + " " + at(4, 44) + o + at(4, 51) + "b")
w(at(5, 43) + o + "\033[2K" + at(5, 51) + "c")
w(at(6, 43) + o + at(6, 44) + "\033[1X" + at(6, 51) + "d")
w(at(7, 43) + o + at(7, 44) + " " + at(7, 51) + "e")
w("\033[9;43HABCDEFGHIJKLMNOP")

labels = {
    3: "3 circle twice. H=1, G=2",
    4: "4 circle, Space, circle. H=1, G=2",
    5: "5 circle, erase Row. H=stale, I=reset",
    6: "6 circle, ECH 1. H=stale, I=reset",
    7: "7 circle, Space. H=stale, I=reset",
}
for y, label in labels.items():
    w(f"\033[{y};1H{label}")

w("\033[11;1HSTEP 1: screenshot P19. Then press Return.")
open("/dev/tty").readline()
w("\033[13;1HDone. Thank you.\033[15;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
