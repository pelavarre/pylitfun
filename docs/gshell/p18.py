#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p18.py

Test on Google Cloud Shell the one rule that p16.py and p17.py suggest: leap to Column X by asking
for Column X + K, where K counts the circles on screen in that Row at that moment, and write a
Space at a circle's own Column to take it off. Each Row says which letter should land where, read
against the A..P ruler that starts at Column 43, where C is Column 45 and H is Column 50.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001F7E0"
k_by_y = {}  # how many circles stand in each Row now


def w(text: str) -> None:
    os.write(1, text.encode())


def leap(y: int, x: int) -> str:
    return f"\033[{y};{x + k_by_y.get(y, 0)}H"


def circle(y: int, x: int) -> str:
    text = leap(y, x) + o
    k_by_y[y] = k_by_y.get(y, 0) + 1
    return text


def off(y: int, x: int) -> str:
    text = leap(y, x) + " "
    k_by_y[y] = k_by_y.get(y, 0) - 1
    return text


w("\033[2J\033[H" + "1234567890" * 6 + " P18")

labels = {
    3: "3 c at C, g at H, 2 circles",
    4: "4 f at H, circle gone",
    5: "5 h at H, 1st gone, 2nd stays",
    6: "6 i at H, by CHA",
}
for y, label in labels.items():
    w(f"\033[{y};1H{label}")

w(circle(3, 43) + circle(3, 47) + leap(3, 45) + "c" + leap(3, 50) + "g")
w(circle(4, 43) + off(4, 43) + leap(4, 50) + "f")
w(circle(5, 43) + circle(5, 47) + off(5, 43) + leap(5, 50) + "h")
w(circle(6, 43) + f"\033[{50 + k_by_y[6]}G" + "i")
w("\033[8;43HABCDEFGHIJKLMNOP")

w("\033[10;1HSTEP 1: screenshot P18. Then press Return.")
open("/dev/tty").readline()
w("\033[12;1HDone. Thank you.\033[14;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
