#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p16.py

Draw a 🟠 on 5 Rows of Google Cloud Shell, jump east and west of it by the Column we ask for plus the
count of 🟠 passed, and write a letter there, so a screenshot shows if each letter lands where its
Row's label wants it, read against the A..P ruler that starts at Column 43.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001F7E0"


def w(text: str) -> None:
    os.write(1, text.encode())


def at(y: int, x: int) -> str:
    return f"\033[{y};{x}H"


w("\033[2J\033[H" + "1234567890" * 6 + " P16")

labels = {
    3: "3 a: east of 1 circle, wants H",
    4: "4 b: east of 2 circles, wants M",
    5: "5 c: between 2 circles, wants C",
    6: "6 e: west, back across 1 circle, wants C",
    7: "7 f: after the circle is gone, wants H",
    9: "9 ruler, A at 43",
}
for y, label in labels.items():
    w(f"\033[{y};1H{label}")

w(at(3, 43) + o + at(3, 51) + "a")
w(at(4, 43) + o + at(4, 48) + o + at(4, 57) + "b")
w(at(5, 43) + o + at(5, 48) + o + at(5, 46) + "c")
w(at(6, 43) + o + at(6, 51) + "d" + "\033[7D" + "e")
w(at(7, 43) + o + at(7, 43) + " " + at(7, 50) + "f")
w("\033[9;43HABCDEFGHIJKLMNOP")

w("\033[11;1HSTEP 1: screenshot P16. Then press Return.")
open("/dev/tty").readline()
w("\033[13;1HDone. Thank you.\033[15;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
