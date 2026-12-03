#!/usr/bin/env python3

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

"""
usage: p21.py

Test on Google Cloud Shell whether a replay of a saved drawing, by Moves relative from Row 1 Column 1,
comes out exact when Rows that hold circles are cleaned by ⎋[⇧M ⎋[⇧L before their Writes, as
sqaxels.py now saves them in io.typescript.

Rows 3, 4, and 5 hold circles from 1, 2, and 3 passes, as in p20.py. Each is cleaned, then written
as AB, a Move East over 3 Cells, and EF. Row 6 holds no circle and gets the same Writes, with no
clean. Rows 8, 9, and 10 hold the same circles as Rows 3, 4, and 5 and get the same Writes with no
clean, so they show what the clean saves us from.

Strike Return once, after the screenshot.
"""

import os

o = "\U0001f7e0"
clean = "\033[M\033[L"  # leaves the Row blank, with a count of 0 circles
row_text = "AB" + "\033[3C" + "EF"  # Columns 1 to 7, with Columns 3 to 5 skipped
home_text = "\033[7D"  # back from Column 8 to Column 1, as io.typescript does


def w(text: str) -> None:
    os.write(1, text.encode())


def write_old_circles(y: int, passes: int) -> None:
    """Put a circle in Columns 3 and 4, and another in Columns 5 and 6, for each pass"""

    for _ in range(passes):
        w(f"\033[{y};3H{o}{o}")


def write_replay_row(y_from: int, y: int, is_clean: bool) -> None:
    """Move down from Row y_from to Row y, then write the Row, and come back to Column 1"""

    w(f"\033[{y - y_from}B")
    if is_clean:
        w(clean)
    w(row_text + home_text)


w("\033[2J\033[H" + "1234567890" * 6 + " P21")

for y, passes in ((3, 1), (4, 2), (5, 3), (8, 1), (9, 2), (10, 3)):
    write_old_circles(y, passes)

w("\033[1;1H")
y_from = 1
for y, is_clean in (
    (3, True),
    (4, True),
    (5, True),
    (6, False),
    (8, False),
    (9, False),
    (10, False),
):
    write_replay_row(y_from, y, is_clean)
    y_from = y

w("\033[3;10HRows 3 4 5 clean, 1 2 3 passes")
w("\033[6;10HRow 6 no circle, no clean")
w("\033[7;1HRows 8 9 10 below are not cleaned")  # Row 7 holds no circle
w("\033[11;1HRows 3 4 5 6 must match: AB, 3 blank, EF. Rows 8 9 10 may keep circles.")
w("\033[12;1HSTEP 1: screenshot P21. Then press Return.")
open("/dev/tty").readline()
w("\033[13;1HDone. Thank you.\033[15;1H")

# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
