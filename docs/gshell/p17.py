#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p17.py

Draw a circle on 3 Rows of Google Cloud Shell, jump by Column to a target that has none West of it, or
all of them East of it, and write a letter there, so a screenshot shows if a leap counts all the
circles in its Row, or only the circles West of its target, read against the A..Z ruler that starts at
Column 40, where B is Column 41, D is 43, E is 44, and F is 45.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001F7E0"


def w(text: str) -> None:
    os.write(1, text.encode())


def at(y: int, x: int) -> str:
    return f"\033[{y};{x}H"


w("\033[2J\033[H" + "1234567890" * 6 + " P17")

labels = {
    3: "3 a: circle only East at 60, leap to 45, E counts all, F counts West only",
    4: "4 b: circles at 43 and 47, leap to 43, B counts all, D counts West only",
    5: "5 c: circle only East at 47, leap to 43, C counts all, D counts West only",
    7: "7 ruler, A at 40",
}
for y, label in labels.items():
    w(f"\033[{y};1H{label}")

w(at(3, 60) + o + at(3, 45) + "a")
w(at(4, 43) + o + at(4, 48) + o + at(4, 43) + "b")
w(at(5, 47) + o + at(5, 43) + "c")
w("\033[7;40HABCDEFGHIJKLMNOPQRSTUVWXYZ")

w("\033[9;1HSTEP 1: screenshot P17. Then press Return.")
open("/dev/tty").readline()
w("\033[11;1HDone. Thank you.\033[13;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
