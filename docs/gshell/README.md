# docs/gshell

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

Probes of how Google Cloud Shell draws and addresses a double-wide 🟠 or 🔵, as read from
screenshots on 2/Dec/2026, run with `python3 docs/gshell/p16.py` in the Shell itself.

## What we measured so far

1. A 🟠 takes 1 Cell and is painted 2 wide, so the Cell East of it paints over its right half.
2. The write head moves 1 Cell after a 🟠, but `⎋[6n` reports 2.
3. `⎋[H`, `⎋[G`, `⎋[C` and `⎋[D` count each 🟠 they pass as 2 Columns, so an absolute leap lands 1
   Cell West per 🟠 passed. A Space written at a 🟠's own Cell, with none passed, takes it off.
4. A zoom, ⌘−, lays every Row that holds a 🟠 out again, out of step, and nothing drawn first
   survived it.

## What p16.py asks

Whether one rule covers east, between, west, and after a removal: leap to Column X plus k, where k
is the count of 🟠 on screen that the leap passes.

## What p22/ holds

A copy of `sqaxels.py`, `litpyglass.py`, and `io.typescript`, as they stood on 2/Dec/2026 once
`sqaxels.py` began to clean each Row with `⎋[⇧M ⎋[⇧L` before its Writes. They run the app itself in
the Shell, with no other branch. Run it in a scratch folder, since a quit saves `io.typescript`:

    ( mkdir -p ~/s && cp -p docs/gshell/p22/io.typescript ~/s/ && cd ~/s && python3 ~/Public/pylitfun/docs/gshell/p22/sqaxels.py -- )

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
