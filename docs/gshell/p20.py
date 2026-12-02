#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p20.py

Test on Google Cloud Shell whether writing a whole Row again, left to right from Column 1, comes
out exact after earlier passes over the same Row left circles and counts behind. Row 3 gets 1 pass,
Row 4 gets 2, Row 5 gets 3, and Row 6 gets 4, each pass moving the circles, so the last pass of
each Row says if the Row shows the same Cells that Row 7 writes in one pass with no circle.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001F7E0"
letters = "ABCDEFGHIJ"
start = 43  # the Column of the first letter


def w(text: str) -> None:
    os.write(1, text.encode())


def form_row_text(label: str, circle_xs: list) -> str:
    """Spell Columns 1 to 52 of a Row, a circle with a Space beside it at each circle x"""

    text = label.ljust(start - 1)
    for x in range(start, start + len(letters)):
        if x in circle_xs:
            text += o
        elif (x - 1) in circle_xs:
            text += " "
        else:
            text += letters[x - start]

    return text


def write_pass(y: int, label: str, circle_xs: list) -> None:
    w(f"\033[{y};1H" + form_row_text(label, circle_xs))


w("\033[2J\033[H" + "1234567890" * 6 + " P20")

passes = [[45], [47], [44, 50], []]
for y in (3, 4, 5, 6):
    count = y - 2  # 1 pass in Row 3, up to 4 in Row 6
    label = f"{y} {count} pass"
    for circle_xs in passes[:count]:
        write_pass(y, label, circle_xs)

w(f"\033[7;1H" + form_row_text("7 none, 1 pass", []))

w("\033[9;1HRow 6 and Row 7 must match. Rows 3-5 each hold the circles of their last pass.")
w("\033[10;1HSTEP 1: screenshot P20. Then press Return.")
open("/dev/tty").readline()
w("\033[12;1HDone. Thank you.\033[14;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
