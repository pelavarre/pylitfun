#!/usr/bin/env python3

r"""
usage: sqaxels.py [--typeahead=BYTES]

draw Square Pixels of two Spaces side by side, and keep the drawing in io.typescript

options:
  --typeahead BYTES  read these Bytes as typed ahead, each after 150ms of Terminal silence

quirks:
  quits when given an unprintable, 3 times in a row, but 100ms or more apart, across less than 3s
  never quits on an arrow key, since it moves the cursor instead, but turns the drawing at a
    Shifted Intercardinal Arrow and flips it at ↑↓ or →←, two opposite Arrows struck together
  never quits on a Space struck alone, which toggles the Pixel at the Cursor between Reverse and
    Plain, but writes each Space of a paste as Text, as Alfa Bravo comes out as Alfa Bravo
  never quits on a ! or a ~ or an é or any other printable Char one Column wide, which writes
    that Char & a Space as the Plain Pair at a West Column, and rests on the East Column of
    that Pair, but writes just that Char at an East Column, and steps East to the next Pixel,
    else stays put when no Pixel fits to the East, so a pasted Twin comes out as Twin
  never quits on an ⌥␢, which sends U+00A0 No-Break Space, & writes a U+0020 Space as one of
    those Chars, so it toggles no Pixel, leaps nothing, & rings no Bell, as for a pasted Space
  leaps the Cursor from an East Column onto the West Column of the next Pixel, else back onto
    its own at the East edge, before it acts on any Strike but a Char, and before a Space
    struck alone toggles, so a Pixel is still toggled, led, and read from its West Column
  never quits on a ⇧⇥ Shift Tab, which writes Arrows at its first Strike, Letters at its second,
    & clears them at its third, as any other Strike but an Arrow clears them, & then starts over
  writes as its Letters C C over each Sqaxel, live or dead, that eight live
    Sqaxels surround, & E E over each other live Sqaxel that is beside a C C or is one of
    four live Sqaxels in a square of 2 by 2, & F F over each other live Sqaxel that has
    live Sqaxels beside it in 3 or more of East, North, West, South, & P P over each live
    Sqaxel that has at most 1 live Sqaxel around it, & O O over each live Sqaxel left that has 3
    or more E E around it, but F F when just 2 such touch one area of E E & C C that has
    no I I, & I I over each left that has an E E to its East, North, West, or South,
    & W W over each live Sqaxel left, or a pair of Arrows as → → when it knows which way the
    wire flows, out of an O O or into an I I, but not where the wire turns a corner
  writes as its Arrows those Arrows, & Arrows over each F F, I I, O O, & P P that
    knows its way too, & writes no C C & no E E, & nothing where a wire turns a corner, &
    nothing over an F F with a dead Sqaxel at each of its four corners, but F F over each F F
    that flows in at 2 or more sides, as when 2 Gates send Out into one F F, which has no
    single clear Input & so flows none out, though each wire flowing in keeps its Arrows
  never quits on a ⇥ Tab, which feeds one Large Circle in at each P P that flows into the
    drawing, a hi 🟠 when the only Chars in the 8 Sqaxels around that P P are 1, else a
    lo 🔵 when they are 0, else none when they are X or x, & first rolls each earlier Large
    Circle one Sqaxel along its wire, stepping into each F F but one that flows in at 2 or more
    sides, where it rolls off the end of its wire, & leaping across each Buffer
    from the F F at one side to the F F at its far side, as a 🔵 for a 🟠 & a 🟠 for a 🔵 when the
    Buffer has a dead C C, & leaping across each Gate of 2 or more I I, from its I I to its O O:
    either Hi In makes an Or Gate send Hi Out, & all Lo In make it send Lo Out, while either Lo In
    makes an And Gate send Lo Out, & all Hi In make it send Hi Out, an And Gate being one with a
    dead C C, & leaping across each Gate of just 1 I I as across a Buffer,
    till it rolls off the end of the wire, or off an I I,
    else rings the Bell & rolls none, when any such P P has no 0 or 1 or X or x, or other Chars,
    or when the Digits and X or x in the 24 Sqaxels within 2 Sqaxels of the P P that don't flow
    into the drawing are other than one same Digit 1..9, or X or x, & holds what each Buffer &
    each Gate sends Out till its Inputs have decided otherwise for as many ⇥ in a row as that
    Digit says, else for 4 ⇥ in a row when no Digit is there, or only X or x, so a caption
    Letter there holds nothing, & paints its E E Blue
    while it sends Lo Out, & Orange while it sends Hi Out, & changes them a few at each ⇥ of
    the hold, the last as it sends the next Out,
    & shows them over the drawing while other Strikes move the Cursor or write Chars,
    but forgets each one whose Sqaxel dies, & forgets them all at the next ⇧⇥
  reads a wire at the middle of a side of a Buffer or a Gate as its O O, never as an I I, since
    only a wire at a corner has 2 or fewer E E around it, so no 1 I I can be drawn mid side
  reads a Char that touches a P P that flows into the drawing, & sits within 2 Sqaxels of a P P that
    does not, both ways, as the mark of the first P P & as the hold, so a 1 there feeds a hi 🟠 &
    holds for 1 ⇥, while a 0 there feeds a lo 🔵 & rings the Bell for the hold
  reads the hold from each P P that does not flow into the drawing, a lone live Sqaxel too
  leaps at launch to Row 1 Column 1, the upper left of the Screen, so each Pixel starts in an odd
    Column, though the Cursor may rest in an even Column after a Char
  never quits on ⎋[⇧L, which inserts a Row at the Cursor, as ⎋[3⇧L inserts three
  never quits on ⎋[⇧M, which deletes the Row at the Cursor, as ⎋[3⇧M deletes three
  never quits on ⎋[2⇧@, which inserts two Chars at the Cursor, as ⎋[4⇧@ inserts four
  never quits on ⎋[2⇧P, which deletes two Chars at the Cursor, as ⎋[4⇧P deletes four
  never quits on ⎋[2'⇧}, which inserts two Columns at the Cursor, as ⎋[4'⇧} inserts four
  never quits on ⎋[2'⇧~, which deletes two Columns at the Cursor, as ⎋[4'⇧~ deletes four
  never quits on ⎋[D, which leaps the Cursor to Row 1, as ⎋[7D leaps it to Row 7
  never quits on ⎋[⇧G, which leaps the Cursor to the Pixel at Column 1, as ⎋[7⇧G to Column 7
  never quits on ⎋[;⇧H, which leaps to the Pixel at Row 1 Column 1, as ⎋[5;7⇧H to Row 5 Column 7
  never quits on ⎋[4⇧C or ⎋[2⇧B, which move the Cursor by Columns or by Rows, as ⎋[2⇧D or ⎋[3⇧A do
  redraws the Screen from what it holds, at ⌃L, and never quits on it, and then flips the Cursor
    between the West Column and the East Column of its Pixel, so a ⌃L ⌃L comes back to where it began
  rings the Bell and does nothing for an input that would leave the grid of Pixels, so for
    an odd count of Columns, as ⎋[⇧@ or ⎋[3⇧C, for a Column that starts no Pixel, as ⎋[8⇧G,
    or for a Move that an edge would chop, as ⎋[32100⇧C
  rings the Bell and does nothing for any other Strike, as for a 中 or ⎋[g
  rings no Bell and does nothing for a Return, which still counts toward the quit
  redraws io.typescript from the upper left of the Screen, and keeps what the Screen holds at quit
  moves the Cursor at quit to Column 1 of the Row 2 below the last Row drawn, else 1, else 0,
    & ends io.typescript with those Moves, so io.typescript holds no Leap, whatever the launch Row

examples:
  python3 pylitglass/sqaxels.py  # show these examples
  chmod +x pylitglass/sqaxels.py
  pylitglass/sqaxels.py --  # draw with the → ↑ ← ↓ Keys and the Space Key
  pylitglass/sqaxels.py --typeahead="$(printf ' \033[C \r\r\r')"  # draw two Pixels and quit
"""

# ⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people


from __future__ import annotations  # backports new Datatype Syntaxes into old Pythons

import dataclasses
import os
import re
import sys
import textwrap
import unicodedata

import litpyglass  # beside this file

_: object  # blocks Mypy from narrowing the Datatype of '_ =' at first mention

if not __debug__:
    raise NotImplementedError([__debug__])  # 'better python3 without -O than with -O'


is_google_cloud_shell = "CLOUD_SHELL" in os.environ  # which counts a Large Circle as 1 Cell


def form_leap_text(y: int, x: int) -> str:
    """Spell the leap to Row Y and Column X, by Column 1 and then ⎋[C in Google Cloud Shell"""

    # Google Cloud Shell counts each Large Circle West of Column X as 2 Columns in ⎋[H and ⎋[G, but
    # as 1 Cell in what it writes and ⎋[C, so its ⎋[H lands 1 Cell West per Large Circle West of X

    assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"
    assert litpyglass.CUF_X.format(79) == "\033[" "79C"

    if is_google_cloud_shell and (x > 1):
        return litpyglass.CUP_Y_X.format(y, 1) + litpyglass.CUF_X.format(x - 1)

    return litpyglass.CUP_Y_X.format(y, x)


_HOLD_4_TABS_ = 4  # a Buffer or a Gate sends its next answer Out after 4 ⇥ of it, else after a Digit
# todo: draw a third And Gate, of Data & Stored, into the Or Gate of each of our Twin D-Latches,
# because a hold of 4 ⇥ hides the Lo that cycles for good when Enable rises over a stored Hi


#
# Run from the Shell Command Line
#


def main() -> None:
    """Run from the Shell Command Line"""

    # Help or don't help

    closing = _main_doc_scrape_closing_()

    shargv = sys.argv[1:]
    if not shargv:
        print()
        print(closing)
        print()

        sys.exit(0)  # exits zero after printing help

    # Draw, else freak

    xxta = "--typeahead="
    typeaheads = list(_.removeprefix(xxta) for _ in shargv if _.startswith(xxta))
    typeahead = os.fsencode("".join(typeaheads))  # todo: tighter parsing of .shargv

    strays = list(_ for _ in shargv if (_ != "--") and not _.startswith(xxta))
    if strays:
        assert False, (shargv,)  # not in: --, --typeahead=BYTES

    sw = SqaxelsWorker()
    sw.show_sqaxels(typeahead=typeahead)

    print()


def _main_doc_scrape_closing_() -> str:
    """Scrape out the last Graf of Main Doc, minus its header"""

    doc = __doc__ or ""  # pylance fears __doc__ is None
    header = "examples:\n"
    index = doc.index(header) + len(header)
    closing = textwrap.dedent(doc[index:]).strip()

    return closing


#
# Edit a drawing of Square Pixels in the Terminal
#


@dataclasses.dataclass(order=True)
class SqaxelsWorker:
    """Edit a drawing of Square Pixels in the Terminal"""

    def show_sqaxels(self, typeahead: bytes) -> litpyglass.TerminalBoss:
        """Move the Cursor with the → ↑ ← ↓ Keys, and toggle the Pixel at it with the Space Key"""

        kd = litpyglass.keyboard_decoder()

        # Choose which Key Caps don't tell us to quit, not even when struck three times quickly

        stalwarts_list = "→ ↑ ← ↓".split()
        stalwarts_list += "⇧← ⇧→ ⌥← ⌥→ ⌥↑ ⌥↓ ⎋⇧← ⎋⇧→".split()
        stalwarts_list += "⇧Fn↑ ⇧Fn↓ ⇧Fn→ ⇧Fn←".split()

        arrow_encodes = tuple(kd.decode_by_echo[_].encode() for _ in stalwarts_list)
        assert tuple(_.decode() for _ in arrow_encodes[:4]) == litpyglass._CARDINAL_ENWS_ARROWS_

        for stalwart_caps in stalwarts_list:
            stalwart_split = litpyglass.InputStrikeTaker.caps_split_arrow_else(stalwart_caps)
            assert stalwart_split, (stalwart_caps,)

            _, stalwart_arrow = stalwart_split
            assert stalwart_arrow in ["←", "↑", "→", "↓"], (stalwart_caps,)

        # Choose the ⎋[⇧L or ⎋[3⇧L that inserts Rows, the ⎋[⇧M or ⎋[3⇧M that deletes them,
        # the ⎋[⇧@ or ⎋[2⇧@ that inserts Chars, the ⎋[⇧P or ⎋[2⇧P that deletes them,
        # the ⎋['⇧} or ⎋[2'⇧} that inserts Columns, the ⎋['⇧~ or ⎋[2'⇧~ that deletes them,
        # the ⎋[D or ⎋[7D that leaps to a Row, the ⎋[⇧G or ⎋[7⇧G that leaps to a Column,
        # the ⎋[;⇧H or ⎋[5;7⇧H that leaps to a Row and a Column, and the ⎋[4⇧C or ⎋[2⇧A that
        # moves by Columns or Rows, to not tell us to quit

        assert litpyglass.IL_Y.format("") == "\033[" "L"
        assert litpyglass.DL_Y.format("") == "\033[" "M"
        assert litpyglass.ICH_X.format("") == "\033[" "@"
        assert litpyglass.DCH_X.format("") == "\033[" "P"
        assert litpyglass.VPA_Y.format("") == "\033[" "d"
        assert litpyglass.CHA_X.format("") == "\033[" "G"
        assert litpyglass.CUP_Y_X.format("", "") == "\033[" ";H"
        assert litpyglass.DECIC_X.format("") == "\033[" "'}"
        assert litpyglass.DECDC_X.format("") == "\033[" "'~"
        assert litpyglass.CUU_Y.format("") == "\033[" "A"
        assert litpyglass.CUD_Y.format("") == "\033[" "B"
        assert litpyglass.CUF_X.format("") == "\033[" "C"
        assert litpyglass.CUB_X.format("") == "\033[" "D"

        xterm_encodes = tuple(_.encode() for _ in kd.xterm_decode_by_echo.values())  # ⎋[1;3⇧D
        arrow_stalwarts = tuple(re.escape(_) for _ in (arrow_encodes + xterm_encodes))
        csi_stalwarts = (
            rb"\033\[[0-9]*[@LMPd]",
            rb"\033\[[0-9]*(G|(;[0-9]*)?H)",
            rb"\033\[[0-9]*'[}~]",
            rb"\033\[[0-9]+[ABCD]",
        )

        # Choose the ⇥ Tab that rolls Large Circles, and the ⇧⇥ Shift Tab that writes Arrows,
        # and then Letters, to not tell us to quit

        tab_stalwarts = (rb"\t", rb"\033\[Z")

        # Choose the ⌃L that redraws the Screen to not tell us to quit

        redraw_stalwarts = (rb"\014",)

        stalwarts = (
            arrow_stalwarts + csi_stalwarts + tab_stalwarts + redraw_stalwarts
        )  # each a Regex of a whole Frame

        # Choose what to write at exit

        assert litpyglass.CR == "\r"
        assert litpyglass.CUU_Y.format("") == "\033[" "A"
        assert litpyglass.CUD_Y.format(litpyglass._MAX_PN_32100_) == "\033[" "32100" "B"
        assert litpyglass.SHOW_CUSR_SM_PSQ25 == "\033[" "?25h"
        assert litpyglass.NO_SGR_PS == "\033[" "m"

        farewells = (
            "\r",  # leaps to left of Screen Row
            "\033[" "m",  # reverts the Text Styles
            "\033[" "?25h",  # shows the Cursor
        )

        farewell_bytes = "".join(farewells).encode()

        # Launch elegantly, almost silently, without printing instructions

        # two Arrows struck together come closer than 99ms on Google Cloud Shell

        assert litpyglass._99_MEGA_NANOS_ == 99 * 10**6

        with litpyglass.TerminalBoss(typeahead=typeahead, farewell_bytes=farewell_bytes) as tb:
            ts = litpyglass.TerminalShadow(tb)
            ist = litpyglass.InputStrikeTaker(ts, arrow_wait_nanos=litpyglass._99_MEGA_NANOS_)

            # Find where the Cursor is and how big the Screen is

            ist.pull_yx_hw_from_ts_else(stalwarts=stalwarts)
            tb.tty_setraw_before_farewell()  # takes ⌃C ⌃D ⌃Z ⌃\ as Input, and Return as b"\r"

            # Choose how to hail now, before farewell later

            assert litpyglass.CR == "\r"
            assert litpyglass.SHOW_CUSR_SM_PSQ25 == "\033[" "?25h"
            assert litpyglass.CUP_Y_X.format(1, 1) == "\033[" "1;1H"

            hails = (
                "\033[" "m",  # reverts the Text Styles
                "\033[" "?25h",  # shows the Real Cursor
                "\033[" "1;1H",  # leaps to the upper left of the Screen
            )
            hail_text = "".join(hails)

            ts.str_write_base_tb(hail_text)  # calls to shadow Hail only after pulling X W Y H
            assert self.is_pixel_place(ts.base_place), (ts.base_place,)  # at Column 1, 3, 5, etc

            assert litpyglass._2_COLUMNS_ == 2
            assert litpyglass._1_ROW_ == 1
            area_width = litpyglass._2_COLUMNS_
            area_height = litpyglass._1_ROW_
            assert ts.is_writeable_base_area(area_width=area_width, area_height=area_height), (
                ts.base_place,
            )

            # Replay the drawing kept by an earlier run, writing what the Screen takes of it

            typescript_path = "io.typescript"
            typescript_text = ""
            if os.path.exists(typescript_path):
                with open(typescript_path, "rb") as f:
                    typescript_text = f.read().decode()

            # Drop the park Moves that end the file, so the Cursor stays where the last quit left it
            # todo: report a Line Feed b"\n" in io.typescript, which now dies at AssertionError('\n')

            # A dump never spells "\r", so the "\r" that starts the park is where the park starts

            unparked_text = re.sub(r"\r(\033\[[0-9]+[AB])?$", repl="", string=typescript_text)

            kept_text, drop_count = ts.str_drop_unwritable_chars(unparked_text)

            chops_before = ts.base.xy_chops
            ts.str_write_base_tb(kept_text)  # so the Shadow knows every Cell
            chop_count = ts.base.xy_chops - chops_before
            assert chop_count >= 0, (chop_count, chops_before)

            # Loop till quit (such as by pressing Return three times quickly)

            is_whole = (chop_count == 0) and (drop_count == 0)
            if is_whole:
                base_place = ts.base_place
                assert self.is_either_column_place(base_place), (base_place,)  # West or East

                self.take_strikes_tb(ts, ist=ist, stalwarts=stalwarts)

            # Quit happy, keeping what the Screen holds, & the Moves that park below it

            leap_text = "\033[" "32100" "B" "\033[" "A"  # leaps to one Screen Row up from last
            if is_whole:
                park_text = self.form_park_text(ts.base)

                # Keep every Move relative, from the Row 1 Column 1 where each launch starts

                dump_text = self.form_clean_dump_text(ts.base)
                assert dump_text.startswith("\033[" "1;1H"), (dump_text[:16],)

                removeprefix = dump_text.removeprefix("\033[" "1;1H")
                encode = (removeprefix + park_text).encode()
                with open(typescript_path, "wb") as f:
                    f.write(encode)

                leap_text = park_text

            ts.str_write_base_tb(leap_text)  # before the farewell, which only reverts & shows

        # Report the counts of what the Screen did not take, after leaving the Terminal

        if not is_whole:
            # todo: name the first Write that an edge chopped, and where
            reports: list[str] = list()
            if chop_count:
                moves = "Move or Leap" if (chop_count == 1) else "Moves or Leaps"
                reports.append(f"{chop_count} {moves} chopped")
            if drop_count:
                chars = "Char" if (drop_count == 1) else "Chars"
                reports.append(f"{drop_count} {chars} not written")

            print(f"{typescript_path}: {' and '.join(reports)} on this Screen")
            sys.exit(1)

        return tb

    def form_park_text(self, layer: litpyglass.TerminalLayer) -> str:
        """Sketch the Moves to Column 1, two Rows below the last Row drawn, else one, else none"""

        row_y = layer.place.row_y
        y_height = layer.place.y_height

        assert litpyglass.CR == "\r"
        assert litpyglass.CUD_Y.format(25) == "\033[" "25" "B"
        assert litpyglass.CUU_Y.format(25) == "\033[" "25" "A"

        drawn_ys = list()
        for (_, y), (write_styles, char) in layer.write_by_xy.items():
            styles_in_force = litpyglass.TerminalLayer.text_styles_in_force(write_styles)
            if (char != " ") or styles_in_force:
                drawn_ys.append(y)

        south_y = max(drawn_ys, default=row_y)  # an empty drawing counts the Cursor
        assert 1 <= south_y <= y_height, (south_y, y_height)

        park_y = min(south_y + 2, y_height)  # two Rows if they fit, else one, else zero
        step_y = park_y - row_y

        move_text = ""  # never a count of 0
        if step_y > 0:
            move_text = litpyglass.CUD_Y.format(step_y)
        if step_y < 0:
            move_text = litpyglass.CUU_Y.format(-step_y)

        park_text = "\r" + move_text
        return park_text

    def form_clean_dump_text(self, layer: litpyglass.TerminalLayer) -> str:
        """Spell the dump of the Layer, with ⎋[⇧M ⎋[⇧L to clean each Row before its Writes"""

        assert litpyglass.DL_Y.format("") == "\033[" "M"
        assert litpyglass.IL_Y.format("") == "\033[" "L"

        # Write a plain Space into each Cell West of the last Write of a Row, as ⎋[⇧L fills a Row,
        # so a dump of what a replay of the dump holds spells the same Bytes again

        last_x_by_y: dict[int, int] = dict()
        for (x, y), (write_styles, char) in layer.write_by_xy.items():
            styles_in_force = litpyglass.TerminalLayer.text_styles_in_force(write_styles)
            if (char != " ") or styles_in_force:
                if (y not in last_x_by_y.keys()) or (x > last_x_by_y[y]):
                    last_x_by_y[y] = x

        write_by_xy = dict(layer.write_by_xy)
        for y, last_x in last_x_by_y.items():
            for x in range(1, min(last_x, layer.place.x_max) + 1):
                if (x, y) not in write_by_xy.keys():
                    write_by_xy[(x, y)] = ((), " ")

        kept_layer = litpyglass.TerminalLayer(
            place=dataclasses.replace(layer.place),
            text_styles=layer.text_styles,
            write_by_xy=write_by_xy,
            xy_chops=0,
        )

        row_texts = kept_layer.form_dump_texts(from_y=1, from_x=1)

        # Put the clean after the Moves that enter the Row

        clean_text = "\033[" "M" "\033[" "L"  # leaves the Row blank

        def form_down_clean_text(down_match: re.Match[str]) -> str:
            """Spell ⎋[2⇧B as ⎋[1⇧B and a clean and ⎋[1⇧B, so each Row it passes over is clean"""

            down_count = int(down_match.group(1) or "1")
            assert down_count >= 1, (down_count,)
            return ("\033[" "1B" + clean_text) * (down_count - 1) + "\033[" "1B"

        clean_row_texts: list[str] = list()
        for row_text in row_texts:
            enters = re.match(r"(?:\033\[[0-9;]*[ABCDH])*", row_text)
            assert enters, (row_text[:16],)

            enter_text = enters.group()
            writes_text = row_text[len(enter_text) :]

            # Clean each Row that the Moves of the Dump pass over below the first Row that holds a
            # Write, so the old Screen never shows through the drawing, but leave the Rows above it

            assert litpyglass.CUD_Y.format(1) == "\033[" "1B"
            if clean_row_texts:
                enter_text = re.sub(r"\033\[([0-9]*)B", form_down_clean_text, enter_text)

            has_char = re.sub(r"\033\[[0-9;]*[A-Za-z]", "", writes_text)  # not just Styles and Moves
            if has_char:
                writes_text = clean_text + writes_text

            clean_row_text = enter_text + writes_text
            clean_row_texts.append(clean_row_text)

        text = "".join(clean_row_texts)
        return text

    def take_strikes_tb(
        self,
        ts: litpyglass.TerminalShadow,
        ist: litpyglass.InputStrikeTaker,
        stalwarts: tuple[bytes, ...],
    ) -> None:
        """Leap at each Arrow, toggle at each Space, & write each ! .. ~, till Strikes end or quit"""

        assert litpyglass.BEL == "\007"

        top_view = ""  # 'Arrows' or 'Letters' while the Top Layer holds them, else ''
        circle_by_xy: dict[tuple[int, int], str] = dict()  # (9, 6): '🟠', while it holds them
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]] = dict()
        # ((21, 7),): ('🔵', '🟠', 3) for the Buffer or Gate that sends 🔵 Out there, after 3 ⇥ of 🟠

        open_frame: litpyglass.TerminalByteFrame | None = None  # the Frame being acted on
        open_length = 0  # the Bytes of the Open Frame already acted on

        for isap in ist.take_input_strikes_and_yield_each_placed(stalwarts=stalwarts):
            strike = isap.strike
            place = isap.place

            # Require the Cursor on a Pixel, West or East, after each input so far

            assert self.is_either_column_place(place), (place,)

            taken = strike.taken
            caps = strike.caps
            printables = strike.printables

            data = strike.to_strike_bytes()  # Bytes from 0, 1, or more Frames

            shifts_arrow = litpyglass.InputStrikeTaker.caps_split_arrow_else(caps)
            strike_shifts, strike_arrow = shifts_arrow or ((), "")  # no Arrow, no shifts
            is_moving_arrow = taken and self.is_leaping_arrow(strike_shifts, arrow_caps=strike_arrow)

            is_only_text = bool(printables) and all(self.is_text_char(_) for _ in printables)

            # Take the ⌥␢ as Text, as the U+0020 Space that the Spacebar no longer writes

            is_text_space = taken and (data == b"\302\240")  # U+00A0 No-Break Space

            # todo: We gave away Spacebar, so we take back ⌥␢ to mean U+0020 Space

            # Leap the Cursor from an East Column onto a West Column, before a taken Strike acts
            # that is not only Text, such as an Arrow, a Control, a Return, or a wide '中'

            # but not before a ⌃L, which flips the Phase itself, after it redraws

            is_redraw = data == b"\014"
            if taken and data and (not is_only_text) and (not is_text_space) and (not is_redraw):
                self.ts_leap_into_phase_tb(ts)

            # Clear the Arrows or Letters out of the Top Layer, if any, before a taken Frame acts,
            # but not before a ⇥ Tab or a ⇧⇥ Shift Tab, and not before an Arrow, which moves the
            # Cursor in the Top Layer while that is on, and not before a Byte of Text, which goes
            # under them, & then clears them. Leave the Large Circles up, since Text goes under
            # them, a Control we forward clears them and they come back after it, and a Bell
            # changes none

            is_tab_or_shift_tab = data in (b"\t", b"\033[Z")
            is_view_kept = (
                is_tab_or_shift_tab or is_moving_arrow or bool(printables) or is_text_space
            )
            if data and (taken or printables) and top_view and (not is_view_kept):
                self.ts_close_top_tb(ts)
                top_view = ""

            # Leap at each Cardinal Arrow, turn the drawing a quarter at each Intercardinal Arrow,
            # and flip it at each ↑↓ or →←

            if taken and strike_arrow:
                self.ts_take_arrow_tb(
                    ts, arrow_shifts=strike_shifts, arrow_caps=strike_arrow, place=place
                )
                circle_by_xy = self.ts_write_live_circles_top_tb(
                    ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )
                continue

            # Write Arrows into the Top Layer at the first ⇧⇥ Shift Tab, Letters & Arrows at
            # the second, and clear them out at the third, so the Base Layer comes back. Write each
            # over the Top Layer, whatever it holds, never clear it first

            if taken and (data == b"\033[Z"):
                next_view_by_view = {"": "Arrows", "Arrows": "Letters", "Letters": ""}
                next_top_view = next_view_by_view[top_view]
                if next_top_view:
                    self.ts_write_letters_top_tb(ts, top_view=next_top_view)
                else:
                    self.ts_close_top_tb(ts)

                top_view = next_top_view
                circle_by_xy = dict()  # forgets the Large Circles
                hold_by_out_xys = dict()  # and what each Buffer & Gate sends Out
                continue

            # Feed a Large Circle in at each Pin that flows into the drawing, and roll the earlier
            # ones along, at a ⇥ Tab, else ring the Bell and leave the Top Layer as it was

            if taken and (data == b"\t"):
                view_circles_holds = self.ts_take_tab_tb(
                    ts, top_view=top_view, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )
                top_view, circle_by_xy, hold_by_out_xys = view_circles_holds
                continue

            # Write as struck, or toss with a Bell, each Control that edits or moves by Pn

            if taken and self.ts_take_control_tb(ts, data=data):
                circle_by_xy = self.ts_write_live_circles_top_tb(
                    ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )
                continue

            # Wait for the Frame to be taken while Bytes are still typed ahead, since
            # an Arrow struck before this Open Frame may be held back and yield after it

            if (not taken) and ts.tb.typeahead:
                circle_by_xy = self.ts_write_live_circles_top_tb(
                    ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )
                continue

            # Take the Chars that arrive fresh, in the Open Frame or when it is taken

            (frame,) = strike.frames  # only a joined Arrow holds two Frames, and it left above
            if frame is not open_frame:
                open_frame = frame
                open_length = 0  # a later Frame, whether or not this Strike took it

            assert len(data) >= open_length, (len(data), open_length)
            fresh_data = data[open_length:]

            fresh_decode = ""
            if printables:  # a Space inside a Control Frame, such as a Mouse report, is no Space
                fresh_decode = fresh_data.decode()
                open_length = len(data)
            if is_text_space:
                fresh_decode = data.decode()  # the one Char U+00A0, which Python calls unprintable

            # Toggle at each Space, and write each other US Ascii Char, in the order they came

            self.ts_take_chars_tb(ts, chars=fresh_decode)

            # Toss with a Bell each taken Strike that is neither an Arrow, nor Text, nor a Control
            # we forward, but toss a Return in silence, which still counts toward the quit

            is_return = data == b"\r"
            is_text_strike = is_only_text or is_text_space
            if taken and data and (not is_text_strike) and (not is_return):  # rings for '中'
                self.ts_ring_bell_tb(ts)

            # Write the Large Circles over the Top Layer after Chars came under it, and write
            # them back into a cleared Top Layer otherwise

            if fresh_decode:
                circle_by_xy = self.ts_rewrite_live_circles_top_tb(
                    ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )
                top_view = ""  # with no Large Circle left, it cleared the Arrows or Letters too
            else:
                circle_by_xy = self.ts_write_live_circles_top_tb(
                    ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
                )

        # Clear the Top Layer, if it is on, before the Caller parks the Cursor

        self.ts_close_top_tb(ts)

        base_place = ts.base_place
        assert self.is_either_column_place(base_place), (base_place,)  # after the last input

    def is_text_char(self, char: str) -> bool:
        """Say if the Char is one printable Char that fills one Column, as 'é' does, '中' does not"""

        assert len(char) == 1, (len(char),)

        width_kind = unicodedata.east_asian_width(char)  # 'W' for '中', 'F' for 'Ａ', 'N' for 'é'
        mark_kind = unicodedata.category(char)  # 'Mn' for the U+0301 in 'é' spelled as 'e' U+0301

        is_wide = width_kind in ("W", "F")
        is_mark = mark_kind in ("Mn", "Mc", "Me")

        is_text = char.isprintable() and (not is_wide) and (not is_mark)  # not U+007F
        return is_text

    def is_leaping_arrow(self, arrow_shifts: tuple[str, ...], arrow_caps: str) -> bool:
        """Say if the Arrow moves the Cursor, as any ENWS Arrow does, or a bare ↗ ↖ ↙ ↘"""

        is_cardinal = arrow_caps in ("→", "↑", "←", "↓")  # ENWS Arrows
        is_bare_intercardinal = (arrow_caps in ("↗", "↖", "↙", "↘")) and (not arrow_shifts)

        is_leaping = is_cardinal or is_bare_intercardinal
        return is_leaping

    def ts_take_arrow_tb(
        self,
        ts: litpyglass.TerminalShadow,
        arrow_shifts: tuple[str, ...],
        arrow_caps: str,
        place: litpyglass.TerminalPlace,
    ) -> None:
        """Leap at an Arrow that moves, else turn the drawing at a Shifted ↗ ↖ ↙ ↘, or flip it"""

        if self.is_leaping_arrow(arrow_shifts, arrow_caps=arrow_caps):
            self.ts_leap_at_arrow_tb(ts, arrow_caps=arrow_caps, place=place)
            return

        self.ts_turn_drawing_tb(ts, caps=arrow_caps)

    def ts_leap_at_arrow_tb(
        self, ts: litpyglass.TerminalShadow, arrow_caps: str, place: litpyglass.TerminalPlace
    ) -> None:
        """Leap the Cursor 1 Pixel toward the Cardinal Arrow, else bounce back, & write no Pair"""

        assert litpyglass.CUF_X.format("") == "\033[" "C"

        # Pick out the bounces back, if these Key Caps are Arrows saying move ahead

        bounce_caps_tuple_by_caps = {  # sorted by Caps Codepoints
            "←": ("→",),  # a Cardinal Arrow bounces only to its opposite
            "↑": ("↓",),
            "→": ("←",),
            "↓": ("↑",),
            "↖": ("↑", "←", "↘"),  # an Intercardinal Arrow settles for the half that fits:
            "↗": ("↑", "→", "↙"),  # just its North or South, else just its East or West,
            "↘": ("↓", "→", "↖"),  # and bounces to its opposite only when neither half fits
            "↙": ("↓", "←", "↗"),
        }

        bounce_caps_tuple = bounce_caps_tuple_by_caps[arrow_caps]

        # Move ahead, or bounce back (so as to avoid nop or spill)

        assert place, (place,)

        try_caps_tuple = (arrow_caps,) + bounce_caps_tuple
        try_leaps = tuple(self.form_leap_text(caps=_) for _ in try_caps_tuple)

        # A leap fits only when the whole Pair fits at the landing place,
        # so the Pair needs its East Column too

        writable_leaps = list(
            _ for _ in try_leaps if ts.is_writable_place_after_strs(text=_ + "\033[" "C")
        )
        assert writable_leaps, (arrow_caps, len(writable_leaps), place)

        # Write no Pair, only the leap ahead or the bounce back, and write it into the Top
        # Layer while that is on, so its Arrows, Letters, & Large Circles stay up

        self.ts_write_leap_tb(ts, leap=writable_leaps[0])

    def ts_turn_drawing_tb(self, ts: litpyglass.TerminalShadow, caps: str) -> None:
        """Clear the Top Layer, then turn or flip the drawing, else ring the Bell if none fits"""

        self.ts_close_top_tb(ts)  # the Top Layer holds nothing of the drawing turned

        turn_text = self.form_turn_text_else(ts, caps=caps)
        if turn_text is None:
            self.ts_ring_bell_tb(ts)
            return

        ts.str_write_base_tb(turn_text)

    def form_turn_text_else(self, ts: litpyglass.TerminalShadow, caps: str) -> str | None:
        """Spell the Writes that turn or flip every Pixel of the drawing, else None if none fits"""

        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"
        assert litpyglass.NO_SGR_PS == "\033[" "m"
        assert litpyglass.REVERSE_SGR_PS7 == "\033[" "7m"

        turn_by_caps = {  # ↗ ↖ ↙ ↘ is counterclockwise from Northeast
            "↗": "clockwise",  # an Arrow toward the East turns clockwise
            "↘": "clockwise",
            "↖": "counterclockwise",  # and an Arrow toward the West, counterclockwise
            "↙": "counterclockwise",
            "↑↓": "flip top to bottom",
            "→←": "flip left to right",
        }
        assert caps in turn_by_caps.keys(), (caps,)
        turn = turn_by_caps[caps]

        base = ts.base
        place = base.place

        # Collect each Cell the drawing holds, from a Reverse Space or a Char, never a Plain Space

        cell_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]] = dict()
        for xy, cell in base.write_by_xy.items():
            cell_styles, cell_text = cell
            is_reverse = litpyglass.REVERSE_SGR_PS7 in cell_styles
            if is_reverse or (cell_text != " "):
                cell_by_xy[xy] = cell

        # Succeed with nothing to write, for a drawing of nothing

        if not cell_by_xy:
            return ""

        # Measure the Pixels the Cells fill, each a Pair of Columns, West then East

        pixel_xys = sorted(set((((x - 1) // 2), y - 1) for (x, y) in cell_by_xy.keys()))
        lefts = list(_[0] for _ in pixel_xys)
        tops = list(_[1] for _ in pixel_xys)

        left, top = min(lefts), min(tops)
        width, height = (max(lefts) - left + 1), (max(tops) - top + 1)

        # Place each Cell turned about the middle of the Pixels, or flipped in place

        new_left = left
        new_top = top
        if turn in ("clockwise", "counterclockwise"):
            new_left = left + ((width - height) // 2)
            new_top = top + ((height - width) // 2)

            # Slide the turned drawing back onto the Screen, when its middle put an edge off it

            screen_width = place.x_max // 2  # Pixels, each a Pair of Columns
            new_left = max(0, min(new_left, screen_width - height))
            new_top = max(0, min(new_top, place.y_height - width))

        new_cell_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]] = dict()
        for xy, cell in cell_by_xy.items():
            x, y = xy
            side = (x - 1) % 2  # 0 West, 1 East
            rx = ((x - 1) // 2) - left
            ry = (y - 1) - top

            new_rx, new_ry = rx, ry
            if turn == "clockwise":
                new_rx, new_ry = (height - 1 - ry), rx
            if turn == "counterclockwise":
                new_rx, new_ry = ry, (width - 1 - rx)
            if turn == "flip top to bottom":
                new_rx, new_ry = rx, (height - 1 - ry)
            if turn == "flip left to right":
                new_rx, new_ry = (width - 1 - rx), ry

            new_xy = ((2 * (new_left + new_rx) + 1 + side), (new_top + new_ry + 1))
            assert new_xy not in new_cell_by_xy.keys(), (new_xy,)
            new_cell_by_xy[new_xy] = cell

        # Fail when any Pixel lands off the Screen, so a Pixel keeps its East Column too

        for new_x, new_y in new_cell_by_xy.keys():
            west_x = new_x - ((new_x - 1) % 2)
            if not (
                (1 <= west_x) and ((west_x + 1) <= place.x_max) and (1 <= new_y <= place.y_height)
            ):
                return None

        # Write a Plain Space over each Cell the drawing held, and then each Cell turned

        plain = litpyglass.NO_SGR_PS  # reverts the Text Styles
        reverse = litpyglass.REVERSE_SGR_PS7  # swaps to color B on F, from color F on B

        texts: list[str] = list()
        for x, y in sorted(cell_by_xy.keys()):
            texts.append(form_leap_text(y, x) + plain + " ")

        for new_xy, cell in sorted(new_cell_by_xy.items()):
            new_x, new_y = new_xy
            cell_styles, cell_text = cell
            styles = reverse if (reverse in cell_styles) else plain
            texts.append(form_leap_text(new_y, new_x) + styles + cell_text + plain)

        # Leap the Cursor back to where it was

        texts.append(form_leap_text(place.row_y, place.column_x))

        join = "".join(texts)
        return join

    def ts_leap_into_phase_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Leap the Cursor from an East Column onto a West Column, else write nothing"""

        layer = ts.top if ts.top else ts.base  # the Top, once it is on
        phase_leap = self.form_phase_leap_if(layer.place)
        if phase_leap:
            self.ts_write_leap_tb(ts, leap=phase_leap)

    def ts_flip_phase_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Step the Cursor from a West Column onto its East Column, else back onto its West Column"""

        place = ts.base_place
        assert self.is_either_column_place(place), (place,)

        is_west = bool(place.column_x % 2)  # a Pixel starts in Column 1, 3, 5, etc

        # Step East within the Pixel from a West Column, which always has its East Column beside it

        assert litpyglass.CUF_X.format("") == "\033[" "C"
        if is_west:
            ts.str_write_base_tb("\033[" "C")

        # Step West within the Pixel from an East Column, so a ⌃L ⌃L comes back to where it began

        assert litpyglass.CUB_X.format("") == "\033[" "D"
        if not is_west:
            ts.str_write_base_tb("\033[" "D")

    def form_phase_leap_if(self, place: litpyglass.TerminalPlace) -> str:
        """Spell the leap from an East Column onto the next West Column, else back, else nothing"""

        assert self.is_either_column_place(place), (place,)

        assert litpyglass.CUF_X.format("") == "\033[" "C"
        assert litpyglass.CUB_X.format("") == "\033[" "D"

        column_x = place.column_x
        x_max = place.x_max

        is_west = bool(column_x % 2)  # a Pixel starts in Column 1, 3, 5, etc
        is_east_fit = (column_x + 2) <= x_max  # the next Pixel fits, its East Column too

        phase_leap = ""  # none from a West Column
        if (not is_west) and is_east_fit:
            phase_leap = "\033[" "C"
        if (not is_west) and (not is_east_fit):
            phase_leap = "\033[" "D"

        return phase_leap

    def ts_close_top_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Undo the Top Layer, if it is on, & take its last Cursor move into the Base Layer"""

        top = ts.top
        if not top:
            return

        top_xy = (top.place.column_x, top.place.row_y)  # where the Arrows left the Cursor
        column_x, row_y = top_xy

        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"

        # Write the Base Layer back over the Top Layer, which leaps the Cursor back to where
        # the Base Layer left it

        ts.undo_top_tb()

        # Leap the Cursor to where it was, when Arrows had moved it in the Top Layer

        base_place = ts.base_place
        base_xy = (base_place.column_x, base_place.row_y)
        if top_xy != base_xy:
            leap = form_leap_text(row_y, column_x)
            ts.str_write_base_tb(leap)

    def ts_write_leap_tb(self, ts: litpyglass.TerminalShadow, leap: str) -> None:
        """Write the leap into the Top Layer while it is on, else into the Base Layer"""

        if ts.top:
            ts.str_write_top_tb(leap)
            return

        ts.str_write_base_tb(leap)

    def ts_take_chars_tb(self, ts: litpyglass.TerminalShadow, chars: str) -> None:
        """Toggle at each Space, & write each other narrow Char, under the Top Layer if it is on"""

        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"

        # Leap the Cursor of the Base Layer to where Arrows moved the Cursor in the Top Layer,
        # which moves no Cursor on Screen

        top_xy = (ts.top.place.column_x, ts.top.place.row_y)
        base_xy = (ts.base_place.column_x, ts.base_place.row_y)
        if chars and ts.top and (top_xy != base_xy):
            top_x, top_y = top_xy
            ts.str_write_base_tb(form_leap_text(top_y, top_x))

        # Toggle or write into the Base Layer, in the order they came

        is_paste = len(chars) >= 2  # a Terminal sends a whole paste in one Read, a Key alone

        for char in chars:

            # Take the ⌥␢, and each Space of a paste, as a Space written as Text

            is_nbsp = char == b"\302\240".decode()  # U+00A0 No-Break Space, from ⌥␢
            is_text_space = is_nbsp or ((char == " ") and is_paste)
            text_char = " " if is_text_space else char  # writes U+0020 Space for it, as Text

            # Leap the Cursor of the Base Layer from an East Column onto a West Column, before
            # each Space toggles

            if (char == " ") and (not is_text_space):
                phase_leap = self.form_phase_leap_if(ts.base_place)
                if phase_leap:
                    ts.str_write_base_tb(phase_leap)

            # Close the Top Layer, if it is on, before a Write that cleans its Row, since the
            # Top Layer forbids editing Rows, and leaves the Cursor where Arrows moved it

            if ts.top and self.form_clean_row_text_if(ts):
                self.ts_close_top_tb(ts)

            cell_x = ts.base_place.column_x
            cell_y = ts.base_place.row_y
            is_west = bool(cell_x % 2)  # a Pixel starts in Column 1, 3, 5, etc

            if (char == " ") and (not is_text_space):
                self.ts_toggle_pixel_tb(ts)
            is_text = ((char != " ") and self.is_text_char(char)) or is_text_space
            if is_text and is_west:
                self.ts_write_char_base_tb(ts, char=text_char)
            if is_text and (not is_west):
                self.ts_write_char_east_base_tb(ts, char=text_char)

            # Forget what the Top Layer held at the Cells written, the Pair or just its East Cell,
            # since the Screen shows the Base Layer there now, and so neither a put back nor an
            # Undo writes them again

            cell_xys = [(cell_x, cell_y)]
            if is_west:
                east_xy = (cell_x + 1, cell_y)
                cell_xys.append(east_xy)

            for cell_xy in cell_xys:
                if cell_xy in ts.top.write_by_xy.keys():
                    ts.top_write_forget(cell_xy)

        # Leap the Cursor of the Top Layer to where a Char stepped the Cursor in the Base Layer,
        # which moves no Cursor on Screen

        next_top_xy = (ts.top.place.column_x, ts.top.place.row_y)
        next_base_xy = (ts.base_place.column_x, ts.base_place.row_y)
        if chars and ts.top and (next_top_xy != next_base_xy):
            next_base_x, next_base_y = next_base_xy
            ts.str_write_top_tb(form_leap_text(next_base_y, next_base_x))

    def ts_take_control_tb(self, ts: litpyglass.TerminalShadow, data: bytes) -> bool:
        """Write the Control as struck if it keeps the Pixels, else a Bell, and say if we know it"""

        # Redraw the Screen at ⌃L, from the Base Layer, after clearing the Top Layer, if it is on

        if data == b"\014":
            self.ts_close_top_tb(ts)
            self.ts_redraw_base_tb(ts)
            self.ts_flip_phase_tb(ts)
            return True

        # Clear the Top Layer, if it is on, before each Control that writes or that leaps from
        # the Cursor, to take the Cursor that Arrows moved into the Base Layer

        # Write as struck the ⎋[⇧L or ⎋[3⇧L that inserts Rows at the Cursor, the ⎋[⇧M or ⎋[3⇧M
        # that deletes them, and the ⎋[D or ⎋[7D that leaps the Cursor to a Row, of any count

        assert litpyglass.IL_Y.format("") == "\033[" "L"
        assert litpyglass.DL_Y.format("") == "\033[" "M"
        assert litpyglass.VPA_Y.format("") == "\033[" "d"

        if re.fullmatch(rb"\033\[[0-9]*[LMd]", data):
            self.ts_close_top_tb(ts)
            ts.str_write_base_tb(data.decode())
            return True

        # Write as struck the ⎋[2⇧@ that inserts Chars, or the ⎋[2⇧P that deletes them, but only
        # of an even count, since an odd count shifts the Pixels East of it half a Pixel askew.
        # A ⎋[32100⇧@ fails an assert in the Layer before any Byte goes out, since it spills

        assert litpyglass.ICH_X.format("") == "\033[" "@"
        assert litpyglass.DCH_X.format("") == "\033[" "P"

        m = re.fullmatch(rb"\033\[([0-9]*)[@P]", data)
        if m:
            if self.is_even_pn_digits(m.group(1)):
                self.ts_close_top_tb(ts)
                ts.str_write_base_tb(data.decode())
            else:
                self.ts_ring_bell_tb(ts)
            return True

        # Leap the Cursor to a Column, as ⎋[⇧G or ⎋[7⇧G says, or to a Row and a Column, as ⎋[;⇧H
        # or ⎋[5;7⇧H says, but only to the West Column of a Pixel that fits. Never see the bare
        # ⎋[⇧H here, since Fn← sends it, as an Arrow above

        assert litpyglass.CHA_X.format("") == "\033[" "G"
        assert litpyglass.CUP_Y_X.format("", "") == "\033[" ";H"

        if re.fullmatch(rb"\033\[[0-9]*(G|(;[0-9]*)?H)", data):
            self.ts_close_top_tb(ts)
            landing = ts.str_place_after_strs_else(data.decode())
            if (landing is not None) and self.is_pixel_place(landing):
                ts.str_write_base_tb(data.decode())
            else:
                self.ts_ring_bell_tb(ts)
            return True

        # Insert Columns at the Cursor, as ⎋[2'⇧} says, or delete them, as ⎋[2'⇧~ says, by an
        # ⎋[⇧@ or an ⎋[⇧P in every Row, since macOS Terminal takes neither, but only of an even count

        assert litpyglass.DECIC_X.format("") == "\033[" "'}"
        assert litpyglass.DECDC_X.format("") == "\033[" "'~"

        m = re.fullmatch(rb"\033\[([0-9]*)'[}~]", data)
        if m:
            if self.is_even_pn_digits(m.group(1)):
                self.ts_close_top_tb(ts)
                columns_edit_text = self.form_columns_edit_text(ts.base_place, data=data)
                ts.str_write_base_tb(columns_edit_text)
            else:
                self.ts_ring_bell_tb(ts)
            return True

        # Move the Cursor by a count of Columns or Rows, as ⎋[4⇧C or ⎋[2⇧B says, but only a Move
        # of an even count of Columns, that no edge chops, and that ends on a Pixel that fits. The
        # bare ⎋[⇧C and the like are the Arrow Keys, which we never see here

        assert litpyglass.CUF_X.format("") == "\033[" "C"

        m = re.fullmatch(rb"\033\[([0-9]+)([ABCD])", data)
        if m:
            self.ts_close_top_tb(ts)
            digits, final = m.groups()
            is_even_or_rows = (final in (b"A", b"B")) or self.is_even_pn_digits(digits)

            decode = data.decode()
            landing = ts.str_place_after_strs_else(decode)
            is_pixel_fit = ts.is_writable_place_after_strs(decode + "\033[" "C")  # East Column too
            is_landing = (landing is not None) and self.is_pixel_place(landing)

            if is_even_or_rows and is_pixel_fit and is_landing:
                ts.str_write_base_tb(decode)
            else:
                self.ts_ring_bell_tb(ts)
            return True

        return False

    def ts_redraw_base_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Erase the Screen, then write the Base Layer back, and the Cursor to where it was"""

        assert litpyglass.ED_PS == "\033[" "{}" "J"
        assert litpyglass.NO_SGR_PS == "\033[" "m"

        dump_text = ts.base.form_dump_text(from_y=1, from_x=1)  # ends at the Cursor and its Styles
        redraw_text = "\033[" "m" "\033[" "2" "J" + dump_text

        ts.tb.bytes_write_flush(redraw_text.encode())  # the Shadow already holds every Cell

    def is_even_pn_digits(self, digits: bytes) -> bool:
        """Say if the Pn spelled by these decimal digits counts an even number, a Pn of 0 as 1"""

        assert (not digits) or digits.isdigit(), (digits,)

        lstrip = digits.lstrip(b"0")  # b'' for a missing Pn or a Pn of 0, which count as 1
        last_digit = lstrip[-1:]  # not int(digits), so no limit on how many digits

        is_even = last_digit in (b"0", b"2", b"4", b"6", b"8")
        return is_even

    def ts_ring_bell_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Write one Bell, to say we toss an input, and change nothing else"""

        assert litpyglass.BEL == "\007"

        ts.str_write_base_tb("\007")

    def is_pixel_place(self, place: litpyglass.TerminalPlace) -> bool:
        """Say if the Cursor sits on the West Column of a Pixel that fits, on a Row of the Screen"""

        column_x = place.column_x
        x_max = place.x_max
        x_width = place.x_width
        row_y = place.row_y
        y_height = place.y_height

        assert 1 <= column_x, (column_x, x_width)
        assert 1 <= x_max <= x_width, (x_max, x_width)

        is_odd = bool(column_x % 2)  # a Pixel starts in Column 1, 3, 5, etc
        is_fit = (column_x + 1) <= x_max  # its East Column is at or West of x_max
        is_row = 1 <= row_y <= y_height

        is_pixel = is_odd and is_fit and is_row
        return is_pixel

    def is_either_column_place(self, place: litpyglass.TerminalPlace) -> bool:
        """Say if the Cursor sits on the West or the East Column of a Pixel that fits, on a Row"""

        column_x = place.column_x
        x_max = place.x_max
        x_width = place.x_width
        row_y = place.row_y
        y_height = place.y_height

        assert 1 <= column_x, (column_x, x_width)
        assert 1 <= x_max <= x_width, (x_max, x_width)

        is_west = bool(column_x % 2)  # a Pixel starts in Column 1, 3, 5, etc
        west_x = column_x if is_west else (column_x - 1)
        is_fit = (west_x >= 1) and ((west_x + 1) <= x_max)  # its East Column is at or West of x_max
        is_row = 1 <= row_y <= y_height

        is_pixel = is_fit and is_row
        return is_pixel

    def form_leap_text(self, caps: str) -> str:
        """Spell the step of one Square Pixel toward an Arrow Key, without any Pair"""

        assert litpyglass.CUU_Y.format("") == "\033[" "A"
        assert litpyglass.CUD_Y.format("") == "\033[" "B"
        assert litpyglass.CUF_X.format("") == "\033[" "C"
        assert litpyglass.CUB_X.format("") == "\033[" "D"

        square_leap_by_caps = {  # for 2x1 Terminal Screen Cells  # sorted by Caps Codepoints
            "←": 2 * "\033[" "D",  # Back West
            "↑": 1 * "\033[" "A",  # Up North
            "→": 2 * "\033[" "C",  # "Forward" East
            "↓": 1 * "\033[" "B",  # Down South
            "↖": 1 * "\033[" "A" + 2 * "\033[" "D",  # Up North, then Back West
            "↗": 1 * "\033[" "A" + 2 * "\033[" "C",  # Up North, then "Forward" East
            "↘": 1 * "\033[" "B" + 2 * "\033[" "C",  # Down South, then "Forward" East
            "↙": 1 * "\033[" "B" + 2 * "\033[" "D",  # Down South, then Back West
        }

        leap = square_leap_by_caps[caps]
        return leap

    def form_columns_edit_text(self, place: litpyglass.TerminalPlace, data: bytes) -> str:
        """Spell the ⎋[⇧@ or the ⎋[⇧P of every Row, for the ⎋['⇧} or the ⎋['⇧~ struck"""

        row_y = place.row_y
        y_height = place.y_height

        assert 1 <= row_y <= y_height, (row_y, y_height)

        assert litpyglass.ICH_X == "\033[" "{}" "@"
        assert litpyglass.DCH_X == "\033[" "{}" "P"
        assert litpyglass.VPA_Y == "\033[" "{}" "d"

        # Pick the ⎋[⇧@ that inserts Chars, else the ⎋[⇧P that deletes them, with the Pn as struck

        m = re.fullmatch(rb"\033\[([0-9]*)'([}~])", data)
        assert m, (data,)

        digits = m.group(1).decode()
        chars_edit = litpyglass.ICH_X if (m.group(2) == b"}") else litpyglass.DCH_X

        # Leap to each Row by ⎋[D, in the same Column, and edit its Chars there

        texts: list[str] = list()
        for y in range(1, y_height + 1):
            texts.append(litpyglass.VPA_Y.format(y))
            texts.append(chars_edit.format(digits))

        # Leap back to the Row of the Cursor, as the Shadow knows it

        texts.append(litpyglass.VPA_Y.format(row_y))

        columns_edit_text = "".join(texts)
        return columns_edit_text

    def ts_toggle_pixel_tb(self, ts: litpyglass.TerminalShadow) -> None:
        """Write the Pair at the Cursor as Reverse if it is not, else as Plain, and stay put"""

        base_place = ts.base_place
        assert self.is_pixel_place(base_place), (base_place,)  # West, after the leap

        assert litpyglass.SP == " "
        assert litpyglass.NO_SGR_PS == "\033[" "m"
        assert litpyglass.REVERSE_SGR_PS7 == "\033[" "7m"

        square = 2 * " "  # two Spaces side by side, one Square Pixel
        plain = litpyglass.NO_SGR_PS  # reverts the Text Styles
        reverse = litpyglass.REVERSE_SGR_PS7  # swaps to color B on F, from color F on B

        assert litpyglass._2_COLUMNS_ == 2
        assert litpyglass._1_ROW_ == 1
        assert ts.is_writeable_base_area(area_width=2, area_height=1), (base_place,)

        # Choose what to leave behind

        gw = litpyglass.GlassWorker()
        back = gw.form_back_text(base_place)

        clean_text = self.form_clean_row_text_if(ts)

        if not self.is_reverse_place(ts):
            base_text = f"{clean_text}{reverse}{square}{plain}{back}"
        else:
            base_text = f"{clean_text}{plain}{square}{back}"

        # Write the Pair into the Base Layer, and back up to the Cursor

        ts.str_write_base_tb(base_text)

    def form_clean_row_text_if(self, ts: litpyglass.TerminalShadow) -> str:
        """Spell ⎋[⇧M ⎋[⇧L to blank the Cursor Row, if the Base Layer holds no Cell in it"""

        assert litpyglass.DL_Y.format("") == "\033[" "M"
        assert litpyglass.IL_Y.format("") == "\033[" "L"

        base = ts.base
        row_y = base.place.row_y

        row_ys = set(y for (x, y) in base.write_by_xy.keys())
        if row_y in row_ys:
            return ""

        clean_text = "\033[" "M" "\033[" "L"  # leaves the Row blank, at the Column it was in
        return clean_text

    def is_reverse_place(self, ts: litpyglass.TerminalShadow) -> bool:
        """Say if the Cell at the Cursor holds a Space written in Reverse"""

        base = ts.base
        base_place = base.place

        write_by_xy = base.write_by_xy
        xy = (base_place.column_x, base_place.row_y)

        # Say no for a Cell never written

        if xy not in write_by_xy.keys():
            return False

        # Say yes only for a Cell written with Reverse in force

        assert litpyglass.REVERSE_SGR_PS7 == "\033[" "7m"

        cell_styles, cell_text = write_by_xy[xy]
        is_reverse = (cell_text == " ") and (litpyglass.REVERSE_SGR_PS7 in cell_styles)
        return is_reverse

    def ts_write_char_base_tb(self, ts: litpyglass.TerminalShadow, char: str) -> None:
        """Write the Char & a Space as the Plain Pair at the Cursor, and rest on its East Column"""

        base_place = ts.base_place
        assert self.is_pixel_place(base_place), (base_place,)  # West

        assert litpyglass.SP == " "
        assert litpyglass.NO_SGR_PS == "\033[" "m"

        assert self.is_text_char(char), (char,)  # the Space only for an ⌥␢

        assert litpyglass.CUF_X.format("") == "\033[" "C"
        assert litpyglass.CUB_X.format("") == "\033[" "D"

        assert litpyglass._2_COLUMNS_ == 2
        assert litpyglass._1_ROW_ == 1
        assert ts.is_writeable_base_area(area_width=2, area_height=1), (base_place,)

        # Look for a whole Pair to fit at the next Sqaxel to the East, so for its East Column too

        east_leap = 2 * "\033[" "C"
        is_east_fit = ts.is_writable_place_after_strs(text=east_leap + "\033[" "C")

        # Write the Char into the West Column and a Space into the East, never Reverse, but step
        # over each Cell that the Screen shows the same already, and then back up one Column, to
        # rest on the East Column of the Pair

        plain = litpyglass.NO_SGR_PS  # reverts the Text Styles
        step = "\033[" "C"  # steps East over a Cell
        back = "\033[" "D"  # steps West over a Cell, as from Column W+1 while waiting to wrap

        west_xy = (base_place.column_x, base_place.row_y)
        east_xy = (base_place.column_x + 1, base_place.row_y)

        west_text = char
        east_text = " "
        if is_east_fit:  # else no step goes East at the East edge
            if self.is_plain_cell_shown(ts, xy=west_xy, char=char):
                west_text = step
            if self.is_plain_cell_shown(ts, xy=east_xy, char=" "):
                east_text = step

        clean_text = self.form_clean_row_text_if(ts)

        base_text = f"{clean_text}{plain}{west_text}{east_text}{back}"

        ts.str_write_base_tb(base_text)

    def ts_write_char_east_base_tb(self, ts: litpyglass.TerminalShadow, char: str) -> None:
        """Write the Char Plain at an East Column, & step East onto the next Pixel if it fits"""

        base_place = ts.base_place
        assert self.is_either_column_place(base_place), (base_place,)
        assert not (base_place.column_x % 2), (base_place,)  # East

        assert litpyglass.NO_SGR_PS == "\033[" "m"

        assert self.is_text_char(char), (char,)  # the Space only for an ⌥␢

        assert litpyglass.CUF_X.format("") == "\033[" "C"
        assert litpyglass.CUB_X.format("") == "\033[" "D"

        assert litpyglass._1_COLUMN_ == 1
        assert litpyglass._1_ROW_ == 1
        assert ts.is_writeable_base_area(area_width=1, area_height=1), (base_place,)

        # Look for a whole Pair to fit at the next Sqaxel to the East, so for its East Column too

        is_east_fit = (base_place.column_x + 2) <= base_place.x_max

        # Write the Char, never a Space after it, but step over the Cell if the Screen shows the
        # same already, so as to rest on the West Column of the next Pixel, else back up over the
        # Char, so as to rest on the East Column and never wait to wrap

        plain = litpyglass.NO_SGR_PS  # reverts the Text Styles
        step = "\033[" "C"  # steps East over a Cell
        back = "\033[" "D"  # steps West over a Cell, as from Column W+1 while waiting to wrap

        xy = (base_place.column_x, base_place.row_y)

        char_text = char
        if is_east_fit and self.is_plain_cell_shown(ts, xy=xy, char=char):
            char_text = step

        clean_text = self.form_clean_row_text_if(ts)

        base_text = f"{clean_text}{plain}{char_text}{back}"
        if is_east_fit:
            base_text = f"{clean_text}{plain}{char_text}"

        ts.str_write_base_tb(base_text)

    def is_plain_cell_shown(
        self, ts: litpyglass.TerminalShadow, xy: tuple[int, int], char: str
    ) -> bool:
        """Say if the Screen shows the Char in Plain at the Cell, as the Base Layer holds it"""

        assert litpyglass.NO_SGR_PS == "\033[" "m"

        # Say no for a Cell that the Top Layer holds, which the Screen shows instead

        if xy in ts.top.write_by_xy.keys():
            return False

        # Say no for a Cell never written, since the Terminal may show old Text there

        write_by_xy = ts.base.write_by_xy
        if xy not in write_by_xy.keys():
            return False

        cell_styles, cell_text = write_by_xy[xy]
        styles_in_force = litpyglass.TerminalLayer.text_styles_in_force(cell_styles)
        is_plain_char = (not styles_in_force) and (cell_text == char)
        return is_plain_char

    def ts_take_tab_tb(
        self,
        ts: litpyglass.TerminalShadow,
        top_view: str,
        circle_by_xy: dict[tuple[int, int], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
    ) -> tuple[
        str, dict[tuple[int, int], str], dict[tuple[tuple[int, int], ...], tuple[str, str, int]]
    ]:
        """Feed & roll the Large Circles, write them, & say what the Top Layer views, else ring"""

        # Ring the Bell, and leave the Top Layer as it was, when a Pin does not say what to feed in,
        # or the Chars around the Output Pins do not say how many ⇥ to hold

        circles_holds = self.form_next_circles_holds_else(
            ts.base, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
        )
        if circles_holds is None:
            self.ts_ring_bell_tb(ts)

            view_circles_holds = (top_view, circle_by_xy, hold_by_out_xys)
            return view_circles_holds

        # Write the Large Circles over the Arrows or Letters, and over the Large Circles, that the
        # Top Layer holds, if any, never clearing it first

        next_circle_by_xy, next_hold_by_out_xys = circles_holds

        self.ts_write_circles_top_tb(
            ts, circle_by_xy=next_circle_by_xy, hold_by_out_xys=next_hold_by_out_xys
        )

        next_view_circles_holds = (
            "",
            next_circle_by_xy,
            next_hold_by_out_xys,
        )  # no Arrows & no Letters
        return next_view_circles_holds

    def form_next_circles_holds_else(
        self,
        base: litpyglass.TerminalLayer,
        circle_by_xy: dict[tuple[int, int], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
    ) -> (
        tuple[dict[tuple[int, int], str], dict[tuple[tuple[int, int], ...], tuple[str, str, int]]]
        | None
    ):
        """Feed a 🟠 or a 🔵 in at each Pin that flows into the drawing, & roll the rest along"""

        write_by_xy = dict(base.write_by_xy)  # clones
        sr = self.form_sqaxels_reading(write_by_xy, place=base.place)

        pin_xys = sr.pin_xys
        flow_pairs = sr.flow_pairs

        # Feed a Large Circle in at each Pin that flows into the drawing, else fail

        feed_circle_by_xy = self.form_feed_circle_by_xy_else(
            write_by_xy, pin_xys=pin_xys, flow_pairs=flow_pairs
        )
        if feed_circle_by_xy is None:
            return None

        next_circle_by_xy = dict(feed_circle_by_xy)  # clones

        # Pick how many ⇥ to hold for from the Chars around the Output Pins, else fail

        hold_tabs = self.form_hold_tabs_else(write_by_xy, pin_xys=pin_xys, flow_pairs=flow_pairs)
        if hold_tabs is None:
            return None

        # Ask each Buffer & each Gate what its Inputs decide now, and hold what it sends Out till
        # they have decided otherwise for that many ⇥ in a row

        area_quads = self.form_area_quads(sr)
        decided_by_out_xys = self.form_decided_by_out_xys(area_quads, circle_by_xy=circle_by_xy)
        next_hold_by_out_xys = self.form_next_hold_by_out_xys(
            decided_by_out_xys, hold_by_out_xys=hold_by_out_xys, hold_tabs=hold_tabs
        )

        # Leap a Large Circle across each Buffer & each Gate that sends one Out, to each of its
        # Outputs, as fast as a step to the next Sqaxel of a wire, but into no Fan that flows in
        # at 2 or more sides, which has no single clear Input, so each Large Circle that rolls
        # along a wire toward it rolls off the end of that wire

        tied_fan_xys = self.form_tied_fan_xys(sr.fan_xys + sr.buffer_fan_xys, flow_pairs=flow_pairs)

        for sent_out_xys, (sent_circle, _, _) in next_hold_by_out_xys.items():
            for sent_out_xy in sent_out_xys:
                if sent_circle and (sent_out_xy not in next_circle_by_xy.keys()):
                    if sent_out_xy not in tied_fan_xys:
                        next_circle_by_xy[sent_out_xy] = sent_circle  # the first found wins

        # Roll each earlier Large Circle into each Sqaxel that its own Sqaxel flows into, stepping
        # into each Fan, but not across a Buffer, which leaps it above

        leap_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = list()
        for kind, in_xys, out_xys, _ in area_quads:
            if kind in ("Buffer", "Inverter"):
                for in_xy in in_xys:
                    for out_xy in out_xys:
                        leap_pair = (in_xy, out_xy)
                        leap_pairs.append(leap_pair)

        for xy, circle in circle_by_xy.items():
            for flow_pair in flow_pairs:
                from_xy, to_xy = flow_pair
                if (from_xy == xy) and (flow_pair not in leap_pairs) and (to_xy not in tied_fan_xys):
                    if to_xy not in next_circle_by_xy.keys():
                        next_circle_by_xy[to_xy] = circle  # the first found wins, where wires meet

        next_circles_holds = (next_circle_by_xy, next_hold_by_out_xys)
        return next_circles_holds

    def form_feed_circle_by_xy_else(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        pin_xys: list[tuple[int, int]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> dict[tuple[int, int], str] | None:
        """Pick the 🟠 or the 🔵 to feed in at each Pin that flows into the drawing, else fail"""

        # Find each Pin that flows into the drawing, and fail when there is none

        from_xys = list(from_xy for (from_xy, _) in flow_pairs)
        feed_pin_xys = list(_ for _ in pin_xys if _ in from_xys)
        if not feed_pin_xys:
            return None

        # Feed a hi 🟠 in at each such Pin with only '1' as the Chars in the 8 Sqaxels around it,
        # else a lo 🔵 with only '0', else no Large Circle with only 'X' or 'x', else fail

        feed_circle_by_xy: dict[tuple[int, int], str] = dict()
        for pin_xy in feed_pin_xys:
            marks = self.form_around_marks(write_by_xy, around_xys=self.form_neighbor_xys(pin_xy))

            is_hi = bool(marks) and all((_ == "1") for _ in marks)
            is_lo = bool(marks) and all((_ == "0") for _ in marks)
            is_x = bool(marks) and all((_ in "Xx") for _ in marks)
            if (not is_hi) and (not is_lo) and (not is_x):
                return None

            if is_x:
                continue  # feeds none, so what flows on from this Pin goes undecided

            assert pin_xy not in feed_circle_by_xy.keys(), (pin_xy,)
            feed_circle_by_xy[pin_xy] = "🟠" if is_hi else "🔵"

        return feed_circle_by_xy

    def form_hold_tabs_else(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        pin_xys: list[tuple[int, int]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> int | None:
        """Pick how many ⇥ to hold each Out, 4 or the Digit past an Output Pin, else fail"""

        assert _HOLD_4_TABS_ == 4

        # Find each Pin that does not flow into the drawing, and its Chars in the 24 Sqaxels
        # within 2 Sqaxels of it, so a Digit may stand one blank Sqaxel off

        from_xys = list(from_xy for (from_xy, _) in flow_pairs)
        out_pin_xys = list(_ for _ in pin_xys if _ not in from_xys)

        marks: list[str] = list()
        for out_pin_xy in out_pin_xys:
            wide_xys = self.form_wide_neighbor_xys(out_pin_xy)
            around_marks = self.form_around_marks(write_by_xy, around_xys=wide_xys)
            marks.extend(_ for _ in around_marks if _ in "0123456789Xx")  # not a caption Letter

        # Hold for 4 ⇥ when no Digit is there, or only X or x, else for as many as the one same
        # Digit 1..9 there says, else fail

        if all((_ in "Xx") for _ in marks):  # true of no Char at all
            return _HOLD_4_TABS_

        mark = marks[0]
        is_mixed = any((_ != mark) for _ in marks)
        if (mark not in "123456789") or is_mixed:
            return None

        digit_tabs = int(mark)
        assert 1 <= digit_tabs <= 9, (digit_tabs,)
        return digit_tabs

    def form_around_marks(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        around_xys: tuple[tuple[int, int], ...],
    ) -> list[str]:
        """List the Chars U+0021..U+007E in these Sqaxels around a Pin"""

        marks: list[str] = list()
        for around_xy in around_xys:
            if around_xy in write_by_xy.keys():
                _, char = write_by_xy[around_xy]
                if "!" <= char <= "~":  # U+0021..U+007E
                    marks.append(char)

        return marks

    def form_area_quads(
        self, sr: SqaxelsReading
    ) -> list[tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]]:
        """List each Gate & each Buffer, as 'And', 'Or', 'Buffer', or 'Inverter', with its Sqaxels"""

        area_quads = list(sr.gate_quads)  # clones

        # Take each Buffer that flows a way we know as a Gate of 1 Input and 1 Output,
        # and take the Buffer with a dead Core as an Inverter

        for in_xy, out_xy, edge_xys in sr.buffer_in_out_edges_triples:
            inverting_xys_list = list(
                _ for _ in sr.inverting_fan_xys_list if (in_xy in _) and (out_xy in _)
            )

            kind = "Inverter" if inverting_xys_list else "Buffer"
            area_quad = (kind, [in_xy], [out_xy], edge_xys)
            area_quads.append(area_quad)  # ('Buffer', [(13, 6)], [(19, 6)], [(15, 5), ...])

        return area_quads

    def form_decided_by_out_xys(
        self,
        area_quads: list[
            tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]
        ],
        circle_by_xy: dict[tuple[int, int], str],
    ) -> dict[tuple[tuple[int, int], ...], str]:
        """Pick the 🟠 or the 🔵 that the Inputs of each Buffer & each Gate decide now, else ''"""

        either_circle_by_kind = {"And": "🔵", "Or": "🟠"}  # either Lo In, else either Hi In
        flip_by_circle = {"🟠": "🔵", "🔵": "🟠"}

        decided_by_out_xys: dict[tuple[tuple[int, int], ...], str] = dict()
        for kind, in_xys, out_xys, _ in area_quads:
            in_circles = list(circle_by_xy[_] for _ in in_xys if _ in circle_by_xy.keys())

            decided_circle = ""  # while the Inputs don't decide

            # Decide Hi Out of an Or Gate when either In is Hi, else Lo Out when all In are Lo,
            # and Lo Out of an And Gate when either In is Lo, else Hi Out when all In are Hi

            if kind in ("And", "Or"):
                either_circle = either_circle_by_kind[kind]
                all_circle = flip_by_circle[either_circle]

                is_either = either_circle in in_circles
                is_all = (len(in_circles) == len(in_xys)) and (not is_either)

                if is_either:
                    decided_circle = either_circle
                if is_all:
                    decided_circle = all_circle

            # Decide the same Out of a Buffer as comes In, and the other Out of an Inverter

            if kind in ("Buffer", "Inverter"):
                for in_circle in in_circles:  # just 1 In
                    decided_circle = flip_by_circle[in_circle] if (kind == "Inverter") else in_circle

            assert kind in ("And", "Or", "Buffer", "Inverter"), (kind,)

            if tuple(out_xys) not in decided_by_out_xys.keys():  # the first found wins
                decided_by_out_xys[tuple(out_xys)] = decided_circle

        return decided_by_out_xys

    def form_next_hold_by_out_xys(
        self,
        decided_by_out_xys: dict[tuple[tuple[int, int], ...], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
        hold_tabs: int,
    ) -> dict[tuple[tuple[int, int], ...], tuple[str, str, int]]:
        """Count each ⇥ of the same answer coming, & send it Out once it came for the hold"""

        assert 1 <= hold_tabs <= 9, (hold_tabs,)

        next_hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]] = dict()
        for out_xys, decided_circle in decided_by_out_xys.items():
            hold = ("", "", 0)  # sends nothing Out, with nothing coming
            if out_xys in hold_by_out_xys.keys():
                hold = hold_by_out_xys[out_xys]

            sent_circle, coming_circle, count = hold

            # Start a count of 1 ⇥ over for something new, else count 1 more ⇥ of the same coming,
            # else forget what was coming, when the Inputs decide what is sent already

            is_sent = decided_circle == sent_circle
            is_coming = (not is_sent) and (decided_circle == coming_circle)

            counted_hold = (sent_circle, decided_circle, 1)
            if is_coming:
                counted_hold = (sent_circle, coming_circle, count + 1)
            if is_sent:
                counted_hold = (sent_circle, "", 0)

            # Send Out what was coming, once it came for as many ⇥ in a row as the hold

            _, counted_coming_circle, counted_count = counted_hold

            next_hold = counted_hold
            if counted_count >= hold_tabs:
                next_hold = (counted_coming_circle, "", 0)

            next_hold_by_out_xys[out_xys] = next_hold  # ('🔵', '🟠', 3)

        return next_hold_by_out_xys

    def ts_write_circles_top_tb(
        self,
        ts: litpyglass.TerminalShadow,
        circle_by_xy: dict[tuple[int, int], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
    ) -> None:
        """Write each Large Circle into the Top Layer, & paint what each Buffer & Gate sends Out"""

        base = ts.base
        top = ts.top

        held_by_xy = self.form_held_by_xy(top)

        layer = top if top else base  # the Top, once it is on
        column_x = layer.place.column_x
        row_y = layer.place.row_y

        assert litpyglass.SP == " "
        assert litpyglass.NO_SGR_PS == "\033[" "m"
        assert litpyglass.BACKGROUND_SGR_PS48_5.format(62) == "\033[" "48;5;62m"
        assert litpyglass.BACKGROUND_SGR_PS48_5.format(173) == "\033[" "48;5;173m"
        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"

        back_leap = form_leap_text(row_y, column_x)  # leaps back to the Cursor

        # Paint the Edges of each Buffer & each Gate Blue while it sends Lo Out, and Orange while
        # it sends Hi Out, each as a Pair of Spaces, by Row and then by Column, and paint none
        # while it sends nothing Out, and none that the Top Layer holds already

        write_by_xy = dict(base.write_by_xy)  # clones
        sr = self.form_sqaxels_reading(write_by_xy, place=base.place)
        area_quads = self.form_area_quads(sr)

        hold_tabs = self.form_hold_tabs_else(
            write_by_xy, pin_xys=sr.pin_xys, flow_pairs=sr.flow_pairs
        )
        if hold_tabs is None:
            assert _HOLD_4_TABS_ == 4
            hold_tabs = _HOLD_4_TABS_  # a bad Char rings at the next ⇥, & paints as 4 till then

        edge_circle_by_xy = self.form_edge_circle_by_xy(
            area_quads, hold_by_out_xys=hold_by_out_xys, hold_tabs=hold_tabs
        )

        sgr_by_circle = {"🔵": "\033[" "48;5;62m", "🟠": "\033[" "48;5;173m"}  # Blue, Orange

        edge_sortables: list[tuple[int, int, str]] = list()
        for (x, y), edge_circle in edge_circle_by_xy.items():
            edge_sortable = (y, x, sgr_by_circle[edge_circle])
            edge_sortables.append(edge_sortable)  # (5, 15, '⎋[48;5;62M')

        edge_sortables.sort()

        write_quads: list[tuple[int, int, str, str]] = list()
        for y, x, sgr in edge_sortables:
            edge_held = (sgr, " ")
            if (held_by_xy.get((x, y)) != edge_held) or (held_by_xy.get((x + 1, y)) != edge_held):
                edge_quad = (y, x, sgr, "  ")
                write_quads.append(edge_quad)  # (5, 15, '⎋[48;5;62M', '  ')

        # Sort the Large Circles by Row and then by Column

        sortables: list[tuple[int, int, str]] = list()
        for (x, y), circle in circle_by_xy.items():
            sortable = (y, x, circle)
            sortables.append(sortable)  # (6, 9, '🟠')

        sortables.sort()

        # Write a Space into the East Column first, and then the Large Circle into the West, since
        # the Terminal draws it 2 Columns wide, but the Layers count it as 1 Column wide, and so
        # leap to each Column by number, and write none that the Top Layer holds already

        circle_quads: list[tuple[int, int, str, str]] = list()
        for y, x, circle in sortables:
            east_quad = (y, x + 1, "", " ")
            west_quad = (y, x, "", circle)

            is_west_held = held_by_xy.get((x, y)) == ("", circle)
            is_east_held = held_by_xy.get((x + 1, y)) == ("", " ")
            if (not is_west_held) or (not is_east_held):
                circle_quads.append(east_quad)
                circle_quads.append(west_quad)

        # Put back the Base Layer at each Cell the Top Layer holds and these Writes leave alone,
        # by Row and then by Column, as when a Large Circle rolled on and none came after it,
        # except where the Top Layer holds the same as the Base Layer already

        kept_xys = list((x, y) for (y, x, _) in edge_sortables + sortables)
        covered_xys = kept_xys + list((x + 1, y) for (x, y) in kept_xys)  # each is 2 Columns wide
        write_quads += self.form_put_back_quads(base, top=top, covered_xys=covered_xys)

        # Write nothing when the Top Layer holds it all already

        if (not write_quads) and (not circle_quads):
            return

        # Write the Edges painted, then the Cells put back, each by Row and then by Column, and
        # then the Large Circles, and leap back to the Cursor

        top_text = self.form_writes_text(write_quads + circle_quads) + back_leap
        ts.str_write_top_tb(top_text)

        # todo: teach the Layers to count a Large Circle as 2 Columns wide

    def form_held_by_xy(
        self, top: litpyglass.TerminalLayer
    ) -> dict[tuple[int, int], tuple[str, str]]:
        """Say what the Top Layer holds at each Cell, as its Text Styles less each ⎋[m, & its Char"""

        held_by_xy: dict[tuple[int, int], tuple[str, str]] = dict()
        for xy, (cell_styles, cell_text) in top.write_by_xy.items():
            held_join = "".join(_ for _ in cell_styles if _ != "\033[" "m")
            held_by_xy[xy] = (held_join, cell_text)  # (9, 6): ('', '🟠')

        return held_by_xy

    def form_put_back_quads(
        self,
        base: litpyglass.TerminalLayer,
        top: litpyglass.TerminalLayer,
        covered_xys: list[tuple[int, int]],
    ) -> list[tuple[int, int, str, str]]:
        """List the Writes that put the Base Layer back at each Cell only the Top Layer holds"""

        held_by_xy = self.form_held_by_xy(top)

        left_yxs = list((y, x) for (x, y) in top.write_by_xy.keys() if (x, y) not in covered_xys)
        left_yxs.sort()

        put_back_quads: list[tuple[int, int, str, str]] = list()
        for y, x in left_yxs:
            cell_styles, cell_text = base.write_by_xy[(x, y)]
            base_join = "".join(_ for _ in cell_styles if _ != "\033[" "m")
            if held_by_xy[(x, y)] != (base_join, cell_text):  # else the Top holds it already
                put_back_quad = (y, x, base_join, cell_text)
                put_back_quads.append(put_back_quad)  # (5, 9, '⎋[7M', ' ')

        return put_back_quads

    def form_writes_text(self, write_quads: list[tuple[int, int, str, str]]) -> str:
        """Spell each Write, its Text Styles when they change, & its leap when it is not next"""

        assert litpyglass.NO_SGR_PS == "\033[" "m"
        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"

        texts: list[str] = list()

        styles_in_force: str | None = None  # unknown, ahead of the first Write
        next_yx: tuple[int, int] | None = None  # unknown likewise
        for y, x, styles, chars in write_quads:
            if styles != styles_in_force:
                texts.append("\033[" "m" + styles)
            if (y, x) != next_yx:
                texts.append(form_leap_text(y, x))

            texts.append(chars)

            styles_in_force = styles
            next_yx = (y, x + len(chars))
            if chars in ["🟠", "🔵"]:
                next_yx = None  # unknown, since the Terminal draws a Large Circle 2 Columns wide

        # Leave Plain in force after the last Write

        if styles_in_force:
            texts.append("\033[" "m")

        text = "".join(texts)
        return text

    def form_edge_circle_by_xy(
        self,
        area_quads: list[
            tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]
        ],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
        hold_tabs: int,
    ) -> dict[tuple[int, int], str]:
        """Pick the 🟠 or the 🔵 that each Edge of each Buffer & each Gate shows, if any"""

        assert 1 <= hold_tabs <= 9, (hold_tabs,)

        edge_circle_by_xy: dict[tuple[int, int], str] = dict()
        for _, _, out_xys, edge_xys in area_quads:
            if tuple(out_xys) not in hold_by_out_xys.keys():
                continue

            sent_circle, coming_circle, count = hold_by_out_xys[tuple(out_xys)]

            # Sort the Edges from the farthest from an Output to the nearest, by steps of 1 Sqaxel,
            # so that the last Edge to change is one beside an Output

            sortables: list[tuple[int, int, int, tuple[int, int]]] = list()
            for edge_xy in edge_xys:
                x, y = edge_xy
                steps = min((abs(x - out_x) // 2) + abs(y - out_y) for (out_x, out_y) in out_xys)

                sortable = (-steps, y, x, edge_xy)
                sortables.append(sortable)  # (-3, 5, 15, (15, 5))

            sortables.sort()
            far_edge_xys = list(_[-1] for _ in sortables)

            # Show what is coming at a few more Edges for each ⇥ of the count, and what is sent
            # at the rest, and so show what is coming at the last Edge only once it is sent, even
            # while a count that came for a longer hold stands over a hold that shrank since

            last_length = max(0, len(far_edge_xys) - 1)
            coming_length = min((count * len(far_edge_xys)) // hold_tabs, last_length)
            assert 0 <= coming_length < max(1, len(far_edge_xys)), (coming_length, count, hold_tabs)

            for index, edge_xy in enumerate(far_edge_xys):
                edge_circle = coming_circle if (index < coming_length) else sent_circle
                if edge_circle:
                    assert edge_xy not in edge_circle_by_xy.keys(), (edge_xy,)
                    edge_circle_by_xy[edge_xy] = edge_circle

        return edge_circle_by_xy

    def ts_write_live_circles_top_tb(
        self,
        ts: litpyglass.TerminalShadow,
        circle_by_xy: dict[tuple[int, int], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
    ) -> dict[tuple[int, int], str]:
        """Write each Large Circle of a live Sqaxel back into a cleared Top Layer, & drop the rest"""

        # Write nothing while the Top Layer is on, since no Strike cleared it

        if ts.top:
            return circle_by_xy

        live_circle_by_xy = self.ts_rewrite_live_circles_top_tb(
            ts, circle_by_xy=circle_by_xy, hold_by_out_xys=hold_by_out_xys
        )
        return live_circle_by_xy

    def ts_rewrite_live_circles_top_tb(
        self,
        ts: litpyglass.TerminalShadow,
        circle_by_xy: dict[tuple[int, int], str],
        hold_by_out_xys: dict[tuple[tuple[int, int], ...], tuple[str, str, int]],
    ) -> dict[tuple[int, int], str]:
        """Write each Large Circle of a live Sqaxel over the Top Layer, & drop the rest"""

        # Drop each Large Circle whose Sqaxel died, as when a Char came, or a Row left

        write_by_xy = ts.base.write_by_xy

        live_circle_by_xy: dict[tuple[int, int], str] = dict()
        for xy, circle in circle_by_xy.items():
            x, y = xy
            east_xy = (x + 1, y)

            if self.is_live_xy(write_by_xy, xy=xy) and (east_xy in write_by_xy.keys()):
                live_circle_by_xy[xy] = circle

        # Write the Large Circles that are left, if any, else clear the Top Layer, if it is on

        if live_circle_by_xy:
            self.ts_write_circles_top_tb(
                ts, circle_by_xy=live_circle_by_xy, hold_by_out_xys=hold_by_out_xys
            )
        else:
            self.ts_close_top_tb(ts)

        return live_circle_by_xy

    def ts_write_letters_top_tb(self, ts: litpyglass.TerminalShadow, top_view: str) -> None:
        """Write the Arrows into the Top Layer, or the Letters & Arrows, over what it holds"""

        base = ts.base
        top = ts.top

        layer = top if top else base  # the Top, once it is on
        column_x = layer.place.column_x
        row_y = layer.place.row_y

        assert litpyglass.SP == " "
        assert litpyglass.NO_SGR_PS == "\033[" "m"
        assert litpyglass.CUP_Y_X.format(25, 80) == "\033[" "25;80H"

        # Take a copy of the Base Layer, and decide from the copy what to write into the Top Layer

        write_by_xy = dict(base.write_by_xy)  # clones
        sr = self.form_sqaxels_reading(write_by_xy, place=base.place)

        core_xys = sr.core_xys
        edge_xys = sr.edge_xys
        fan_xys = sr.fan_xys
        pin_xys = sr.pin_xys
        wire_xys = sr.wire_xys
        input_xys = sr.input_xys
        gate_output_xys = sr.gate_output_xys
        buffer_fan_xys = sr.buffer_fan_xys
        side_xys_by_xy = sr.side_xys_by_xy
        flow_pairs = sr.flow_pairs

        all_fan_xys = fan_xys + buffer_fan_xys

        wire_arrow_by_xy = self.form_wire_arrow_by_xy(
            wire_xys, side_xys_by_xy=side_xys_by_xy, flow_pairs=flow_pairs
        )
        port_arrow_by_xy = self.form_port_arrow_by_xy(
            all_fan_xys,
            output_xys=gate_output_xys,
            input_xys=input_xys,
            edge_xys=edge_xys,
            side_xys_by_xy=side_xys_by_xy,
            flow_pairs=flow_pairs,
        )

        pin_arrow_by_xy = self.form_wire_arrow_by_xy(
            pin_xys, side_xys_by_xy=side_xys_by_xy, flow_pairs=flow_pairs
        )

        all_arrow_by_xy = dict(wire_arrow_by_xy)  # clones
        for some_arrow_by_xy in (port_arrow_by_xy, pin_arrow_by_xy):
            for xy, arrow in some_arrow_by_xy.items():
                assert xy not in all_arrow_by_xy.keys(), (xy,)
                all_arrow_by_xy[xy] = arrow

        # Sort the pairs of Letters and of Arrows by Row and then by Column, both with the Letters
        # over each Fan, Input, Output, & Pin, and with the Arrows over them and no C C & no E E

        pair_xys_pairs = (
            ("CC", core_xys),  # Core
            ("EE", edge_xys),  # Edge
            ("FF", fan_xys),  # Fan
            ("FF", buffer_fan_xys),  # Fan at the middle of a side of a Buffer
            ("PP", pin_xys),  # Pin
            ("OO", gate_output_xys),  # Output
            ("II", input_xys),  # Input
            ("WW", wire_xys),  # Wire
        )

        # Pick no one Arrow where a wire turns a corner, since it flows two ways there,
        # nor at a Fan with a dead Sqaxel at each of its four corners, since it flows in one way
        # and out two or three, but show the Letters F F over a Fan that flows in 2 or more ways

        corner_wire_xys = self.form_corner_wire_xys(wire_xys, side_xys_by_xy=side_xys_by_xy)

        tied_fan_xys = self.form_tied_fan_xys(all_fan_xys, flow_pairs=flow_pairs)
        flowing_fan_xys = list(_ for _ in all_fan_xys if _ not in tied_fan_xys)
        corner_fan_xys = self.form_corner_fan_xys(write_by_xy, fan_xys=flowing_fan_xys)

        straight_arrow_by_xy = dict(
            (xy, arrow) for (xy, arrow) in wire_arrow_by_xy.items() if xy not in corner_wire_xys
        )
        letter_sortables = self.form_sortables(pair_xys_pairs, arrow_by_xy=straight_arrow_by_xy)

        all_sortables = self.form_sortables(pair_xys_pairs, arrow_by_xy=all_arrow_by_xy)

        just_live_xys = corner_wire_xys + corner_fan_xys  # shown just as live, with nothing over
        direction_sortables = list(
            (y, x, pair)
            for (y, x, pair) in all_sortables
            if (pair not in ("CC", "EE")) and ((x, y) not in just_live_xys)
        )

        # Hold a plain Space in the Base Layer at each Cell of a Core that was never written,
        # since a dead Sqaxel is a Plain Pair, and since the Undo puts back only what the Base
        # Layer holds, but only for the Letters, which write C C over each Core

        if top_view == "Arrows":
            top_sortables = direction_sortables
        else:
            assert top_view == "Letters", (top_view,)
            top_sortables = letter_sortables
            self.ts_hold_dead_cores_base(ts, core_xys=core_xys, write_by_xy=write_by_xy)

        # Clear the Top Layer when there are no pairs to write

        if not top_sortables:
            self.ts_close_top_tb(ts)
            return

        # Write each pair that the Top Layer does not hold already, and put the Base Layer back at
        # each Cell that only the Top Layer holds, by Row and then by Column, and leap back to
        # the Cursor

        held_by_xy = self.form_held_by_xy(top)

        write_quads: list[tuple[int, int, str, str]] = list()
        covered_xys: list[tuple[int, int]] = list()
        for y, x, pair in top_sortables:
            west_xy = (x, y)
            east_xy = (x + 1, y)

            is_west_held = held_by_xy.get(west_xy) == ("", pair[0])
            is_east_held = held_by_xy.get(east_xy) == ("", pair[1])
            if (not is_west_held) or (not is_east_held):
                write_quad = (y, x, "", pair)
                write_quads.append(write_quad)  # (6, 11, '', 'CC')

            covered_xys += [west_xy, east_xy]

        write_quads += self.form_put_back_quads(base, top=top, covered_xys=covered_xys)
        write_quads.sort()

        if not write_quads:
            return

        back_leap = form_leap_text(row_y, column_x)  # leaps back to the Cursor

        top_text = self.form_writes_text(write_quads) + back_leap
        ts.str_write_top_tb(top_text)

    def form_sqaxels_reading(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
    ) -> SqaxelsReading:
        """Sort the Sqaxels of a drawing into Cores, Edges, Fans, Pins, & more, and find its flows"""

        core_xys = self.form_core_xys(write_by_xy, place=place)
        edge_xys = self.form_edge_xys(write_by_xy, place=place, core_xys=core_xys)

        core_edge_xys = core_xys + edge_xys
        fan_xys = self.form_fan_xys(write_by_xy, place=place, core_edge_xys=core_edge_xys)

        pin_xys = self.form_pin_xys(write_by_xy, place=place)

        found_xys = core_xys + edge_xys + fan_xys + pin_xys
        left_xys = self.form_wire_xys(write_by_xy, place=place, found_xys=found_xys)

        # Sort each live Sqaxel left by the Edges around it: an Output has 3 or more in its
        # eight ways, an Input has fewer but has one at its side, to its East, North, West,
        # or South, and a Wire has none at its side, though it may pass one at its corner

        output_xys: list[tuple[int, int]] = list()
        input_xys: list[tuple[int, int]] = list()
        wire_xys: list[tuple[int, int]] = list()
        for left_xy in left_xys:
            x, y = left_xy
            side_xys = ((x + 2, y), (x, y - 1), (x - 2, y), (x, y + 1))  # East North West South

            around_xys = list(_ for _ in self.form_neighbor_xys(left_xy) if _ in edge_xys)
            beside_xys = list(_ for _ in side_xys if _ in edge_xys)

            if len(around_xys) >= 3:
                output_xys.append(left_xy)
            if (len(around_xys) <= 2) and beside_xys:
                input_xys.append(left_xy)
            if (len(around_xys) <= 2) and not beside_xys:
                wire_xys.append(left_xy)

        # Take as Fans the Outputs of each Buffer, which is a beefed up wire, not a gate

        buffer_fan_xys_list = self.form_buffer_fan_xys_list(
            core_xys, edge_xys=edge_xys, output_xys=output_xys, input_xys=input_xys
        )

        buffer_fan_xys: list[tuple[int, int]] = list()
        for xys in buffer_fan_xys_list:
            for xy in xys:
                if xy not in buffer_fan_xys:
                    buffer_fan_xys.append(xy)

        gate_output_xys = list(_ for _ in output_xys if _ not in buffer_fan_xys)

        inverting_fan_xys_list = self.form_inverting_fan_xys_list(
            write_by_xy,
            core_xys=core_xys,
            edge_xys=edge_xys,
            buffer_fan_xys_list=buffer_fan_xys_list,
        )

        gate_quads = self.form_gate_quads(
            write_by_xy,
            core_xys=core_xys,
            edge_xys=edge_xys,
            gate_output_xys=gate_output_xys,
            input_xys=input_xys,
        )

        # Find which way each Wire, Pin, Fan, Output, and Input flows, when the Outputs and
        # Inputs say, taking each Pin as the open end of a wire

        all_fan_xys = fan_xys + buffer_fan_xys
        wire_pin_xys = wire_xys + pin_xys
        join_xys = wire_pin_xys + all_fan_xys + gate_output_xys + input_xys

        side_xys_by_xy = self.form_side_xys_by_xy(join_xys, buffer_fan_xys_list=buffer_fan_xys_list)
        flow_pairs = self.form_flow_pairs(
            side_xys_by_xy,
            wire_xys=wire_pin_xys,
            fan_xys=all_fan_xys,
            output_xys=gate_output_xys,
            input_xys=input_xys,
        )

        buffer_in_out_edges_triples = self.form_buffer_in_out_edges_triples(
            core_xys,
            edge_xys=edge_xys,
            buffer_fan_xys_list=buffer_fan_xys_list,
            flow_pairs=flow_pairs,
        )

        sr = SqaxelsReading(
            core_xys=core_xys,
            edge_xys=edge_xys,
            fan_xys=fan_xys,
            pin_xys=pin_xys,
            wire_xys=wire_xys,
            input_xys=input_xys,
            gate_output_xys=gate_output_xys,
            buffer_fan_xys=buffer_fan_xys,
            inverting_fan_xys_list=inverting_fan_xys_list,
            gate_quads=gate_quads,
            buffer_in_out_edges_triples=buffer_in_out_edges_triples,
            side_xys_by_xy=side_xys_by_xy,
            flow_pairs=flow_pairs,
        )

        return sr

    def form_corner_wire_xys(
        self,
        wire_xys: list[tuple[int, int]],
        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]],
    ) -> list[tuple[int, int]]:
        """List each Wire that turns a corner, joined at 2 sides not across from each other"""

        corner_wire_xys: list[tuple[int, int]] = list()
        for wire_xy in wire_xys:
            x, y = wire_xy

            east_west_xys = [(x + 2, y), (x - 2, y)]
            north_south_xys = [(x, y - 1), (x, y + 1)]

            side_xys = side_xys_by_xy[wire_xy]  # in the order of East, North, West, South
            if len(side_xys) == 2:
                if side_xys not in (east_west_xys, north_south_xys):
                    corner_wire_xys.append(wire_xy)

        return corner_wire_xys

    def form_corner_fan_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        fan_xys: list[tuple[int, int]],
    ) -> list[tuple[int, int]]:
        """List each Fan that has a dead Sqaxel at each of its four corners"""

        corner_fan_xys: list[tuple[int, int]] = list()
        for fan_xy in fan_xys:
            x, y = fan_xy
            diagonal_xys = (
                (x - 2, y - 1),  # Northwest
                (x + 2, y - 1),  # Northeast
                (x - 2, y + 1),  # Southwest
                (x + 2, y + 1),  # Southeast
            )

            live_xys = list(_ for _ in diagonal_xys if self.is_live_xy(write_by_xy, xy=_))
            if not live_xys:
                corner_fan_xys.append(fan_xy)

        return corner_fan_xys

    def form_sortables(
        self,
        pair_xys_pairs: tuple[tuple[str, list[tuple[int, int]]], ...],
        arrow_by_xy: dict[tuple[int, int], str],
    ) -> list[tuple[int, int, str]]:
        """List a pair of Arrows for each Sqaxel that has an Arrow, else its pair of Letters"""

        sortables: list[tuple[int, int, str]] = list()
        for pair, xys in pair_xys_pairs:
            for xy in xys:
                x, y = xy
                if xy not in arrow_by_xy.keys():
                    sortable = (y, x, pair)
                    sortables.append(sortable)  # (6, 11, 'CC')

        for (x, y), arrow in arrow_by_xy.items():
            sortable = (y, x, 2 * arrow)
            sortables.append(sortable)  # (8, 15, '→→')

        sortables.sort()

        return sortables

    def ts_hold_dead_cores_base(
        self,
        ts: litpyglass.TerminalShadow,
        core_xys: list[tuple[int, int]],
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
    ) -> None:
        """Hold a plain Space in the Base Layer at each Cell of a Core never written, writing none"""

        # Write nothing to the Screen, since the Letters write over each such Cell next, and since
        # a Cell never written is a plain Space already

        for x, y in core_xys:
            for cell_x in (x, x + 1):
                cell_xy = (cell_x, y)
                if cell_xy not in write_by_xy.keys():
                    ts.base_space_hold(cell_xy)  # (11, 6)

    def form_core_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
    ) -> list[tuple[int, int]]:
        """List the West Column & Row of each Sqaxel, live or dead, that 8 live Sqaxels surround"""

        x_max = place.x_max
        y_height = place.y_height

        assert 2 <= x_max, (x_max,)
        assert 1 <= y_height, (y_height,)

        core_xys: list[tuple[int, int]] = list()
        for y in range(1, y_height + 1):  # by Row and then by Column
            for x in range(1, x_max, 2):  # a Sqaxel starts in an odd Column: 1, 3, 5, etc
                xy = (x, y)
                neighbor_xys = self.form_neighbor_xys(xy)

                # Count no Sqaxel as live off the Screen, so no Core touches an edge of the Screen

                if all(self.is_live_xy(write_by_xy, xy=_) for _ in neighbor_xys):
                    core_xys.append(xy)

        return core_xys

    def form_edge_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
        core_xys: list[tuple[int, int]],
    ) -> list[tuple[int, int]]:
        """List each live Sqaxel that is no Core, but is beside a Core or in a 2 by 2 of live ones"""

        x_max = place.x_max
        y_height = place.y_height

        assert 2 <= x_max, (x_max,)
        assert 1 <= y_height, (y_height,)

        edge_xys: list[tuple[int, int]] = list()

        # Take each Sqaxel beside a Core, each once, since a dead Core is in no square of live ones

        for core_xy in core_xys:
            for xy in self.form_neighbor_xys(core_xy):
                assert self.is_live_xy(write_by_xy, xy=xy), (xy, core_xy)  # else no Core

                if (xy not in core_xys) and (xy not in edge_xys):
                    edge_xys.append(xy)

        # Look for a square of four live Sqaxels, to the East & South of each Sqaxel of the Screen

        for y in range(1, y_height + 1):  # by Row and then by Column
            for x in range(1, x_max, 2):  # a Sqaxel starts in an odd Column: 1, 3, 5, etc
                square_xys = (
                    (x, y),  # Northwest
                    (x + 2, y),  # Northeast
                    (x, y + 1),  # Southwest
                    (x + 2, y + 1),  # Southeast
                )

                # Take all four Sqaxels of a square of live ones, each once, a wire being too thin

                if all(self.is_live_xy(write_by_xy, xy=_) for _ in square_xys):
                    for xy in square_xys:
                        if (xy not in core_xys) and (xy not in edge_xys):
                            edge_xys.append(xy)

        return edge_xys

    def form_fan_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
        core_edge_xys: list[tuple[int, int]],
    ) -> list[tuple[int, int]]:
        """List each live Sqaxel, no Core & no Edge, that has live ones in 3 or more of E N W S"""

        x_max = place.x_max
        y_height = place.y_height

        assert 2 <= x_max, (x_max,)
        assert 1 <= y_height, (y_height,)

        fan_xys: list[tuple[int, int]] = list()
        for y in range(1, y_height + 1):  # by Row and then by Column
            for x in range(1, x_max, 2):  # a Sqaxel starts in an odd Column: 1, 3, 5, etc
                xy = (x, y)
                cardinal_xys = (
                    (x + 2, y),  # East
                    (x, y - 1),  # North
                    (x - 2, y),  # West
                    (x, y + 1),  # South
                )

                # Count the live Sqaxels in the four Cardinal Directions: the end of a wire has 1,
                # and its runs and its bends have 2, so a Fan joins wires

                live_xys = list(_ for _ in cardinal_xys if self.is_live_xy(write_by_xy, xy=_))
                if self.is_live_xy(write_by_xy, xy=xy) and (len(live_xys) >= 3):
                    if xy not in core_edge_xys:
                        fan_xys.append(xy)

        return fan_xys

    def form_pin_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
    ) -> list[tuple[int, int]]:
        """List the West Column & Row of each live Sqaxel with at most 1 live Sqaxel around it"""

        x_max = place.x_max
        y_height = place.y_height

        assert 2 <= x_max, (x_max,)
        assert 1 <= y_height, (y_height,)

        pin_xys: list[tuple[int, int]] = list()
        for y in range(1, y_height + 1):  # by Row and then by Column
            for x in range(1, x_max, 2):  # a Sqaxel starts in an odd Column: 1, 3, 5, etc
                xy = (x, y)
                neighbor_xys = self.form_neighbor_xys(xy)

                # Count each Sqaxel off the Screen as dead, so a Pin may touch an edge of the Screen

                live_xys = list(_ for _ in neighbor_xys if self.is_live_xy(write_by_xy, xy=_))
                if self.is_live_xy(write_by_xy, xy=xy) and (len(live_xys) <= 1):
                    pin_xys.append(xy)  # alone, or the open end of a wire

        return pin_xys

    def form_wire_xys(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        place: litpyglass.TerminalPlace,
        found_xys: list[tuple[int, int]],
    ) -> list[tuple[int, int]]:
        """List the West Column & Row of each live Sqaxel that is no Core, Edge, Fan, or Pin"""

        x_max = place.x_max
        y_height = place.y_height

        assert 2 <= x_max, (x_max,)
        assert 1 <= y_height, (y_height,)

        wire_xys: list[tuple[int, int]] = list()
        for y in range(1, y_height + 1):  # by Row and then by Column
            for x in range(1, x_max, 2):  # a Sqaxel starts in an odd Column: 1, 3, 5, etc
                xy = (x, y)
                if self.is_live_xy(write_by_xy, xy=xy) and (xy not in found_xys):
                    wire_xys.append(xy)

        return wire_xys

    def form_buffer_fan_xys_list(
        self,
        core_xys: list[tuple[int, int]],
        edge_xys: list[tuple[int, int]],
        output_xys: list[tuple[int, int]],
        input_xys: list[tuple[int, int]],
    ) -> list[list[tuple[int, int]]]:
        """List the 2 Fans of each Buffer, an area of Edges & Cores with just 2 Wires at its sides"""

        buffer_fan_xys_list: list[list[tuple[int, int]]] = list()

        area_xys_list = self.form_area_xys_list(core_xys + edge_xys)
        for area_xys in area_xys_list:
            # Find the Outputs and the Inputs that touch this area, in any of their eight ways

            area_output_xys: list[tuple[int, int]] = list()
            for output_xy in output_xys:
                touch_xys = list(_ for _ in self.form_neighbor_xys(output_xy) if _ in area_xys)
                if touch_xys:
                    area_output_xys.append(output_xy)

            area_input_xys: list[tuple[int, int]] = list()
            for input_xy in input_xys:
                touch_xys = list(_ for _ in self.form_neighbor_xys(input_xy) if _ in area_xys)
                if touch_xys:
                    area_input_xys.append(input_xy)

            # Take just 2 Wires at its sides, each with 3 or more Edges around it, and no Input,
            # as the 2 Fans of a Buffer, and take more than 2 as no Buffer

            if (len(area_output_xys) == 2) and (not area_input_xys):
                buffer_fan_xys_list.append(area_output_xys)

        return buffer_fan_xys_list

    def form_inverting_fan_xys_list(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        core_xys: list[tuple[int, int]],
        edge_xys: list[tuple[int, int]],
        buffer_fan_xys_list: list[list[tuple[int, int]]],
    ) -> list[list[tuple[int, int]]]:
        """List the 2 Fans of each Buffer that inverts, which has a dead Core in its area"""

        dead_core_xys = list(_ for _ in core_xys if not self.is_live_xy(write_by_xy, xy=_))
        area_xys_list = self.form_area_xys_list(core_xys + edge_xys)

        inverting_fan_xys_list: list[list[tuple[int, int]]] = list()
        for buffer_fan_xys in buffer_fan_xys_list:
            for area_xys in area_xys_list:
                # Find the area that both Fans of this Buffer touch, in any of their eight ways

                touch_fan_xys: list[tuple[int, int]] = list()
                for fan_xy in buffer_fan_xys:
                    touch_xys = list(_ for _ in self.form_neighbor_xys(fan_xy) if _ in area_xys)
                    if touch_xys:
                        touch_fan_xys.append(fan_xy)

                # Take the Buffer as one that inverts, when a dead Core is in its area

                area_dead_core_xys = list(_ for _ in dead_core_xys if _ in area_xys)
                if (len(touch_fan_xys) == 2) and area_dead_core_xys:
                    inverting_fan_xys_list.append(buffer_fan_xys)

        return inverting_fan_xys_list

    def form_gate_quads(
        self,
        write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]],
        core_xys: list[tuple[int, int]],
        edge_xys: list[tuple[int, int]],
        gate_output_xys: list[tuple[int, int]],
        input_xys: list[tuple[int, int]],
    ) -> list[tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]]:
        """List each Gate & its Sqaxels, as 'And' or 'Or', or of 1 Input as 'Buffer' or 'Inverter'"""

        dead_core_xys = list(_ for _ in core_xys if not self.is_live_xy(write_by_xy, xy=_))
        area_xys_list = self.form_area_xys_list(core_xys + edge_xys)

        gate_quads: list[
            tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]
        ] = list()
        for area_xys in area_xys_list:
            # Find the Inputs that flow into this area, each at a Sqaxel of the area at its side

            area_input_xys: list[tuple[int, int]] = list()
            for input_xy in input_xys:
                x, y = input_xy
                side_xys = ((x + 2, y), (x, y - 1), (x - 2, y), (x, y + 1))  # East North West South

                beside_xys = list(_ for _ in side_xys if _ in area_xys)
                if beside_xys:
                    area_input_xys.append(input_xy)

            # Find the Outputs that flow out of this area, each with 3 or more of its Sqaxels
            # around it, and not the Output of another area that only touches this one

            area_output_xys: list[tuple[int, int]] = list()
            for output_xy in gate_output_xys:
                around_xys = list(_ for _ in self.form_neighbor_xys(output_xy) if _ in area_xys)
                if len(around_xys) >= 3:
                    area_output_xys.append(output_xy)

            # Take the area as an And Gate when it has a dead Core, else as an Or Gate, but take
            # the area of just 1 Input as an Inverter when it has a dead Core, else as a Buffer

            area_dead_core_xys = list(_ for _ in dead_core_xys if _ in area_xys)
            gate_kind = "And" if area_dead_core_xys else "Or"
            buffer_kind = "Inverter" if area_dead_core_xys else "Buffer"
            kind = gate_kind if (len(area_input_xys) >= 2) else buffer_kind

            area_edge_xys = list(_ for _ in area_xys if _ in edge_xys)

            if area_input_xys and area_output_xys:
                gate_quad = (kind, area_input_xys, area_output_xys, area_edge_xys)
                gate_quads.append(
                    gate_quad
                )  # ('And', [(13, 6), (13, 8)], [(21, 7)], [(15, 6), ...])

        return gate_quads

    def form_buffer_in_out_edges_triples(
        self,
        core_xys: list[tuple[int, int]],
        edge_xys: list[tuple[int, int]],
        buffer_fan_xys_list: list[list[tuple[int, int]]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> list[tuple[tuple[int, int], tuple[int, int], list[tuple[int, int]]]]:
        """List the Fans that each Buffer flows in from & out into, with the Edges of that Buffer"""

        area_xys_list = self.form_area_xys_list(core_xys + edge_xys)

        buffer_in_out_edges_triples: list[
            tuple[tuple[int, int], tuple[int, int], list[tuple[int, int]]]
        ] = list()
        for buffer_fan_xys in buffer_fan_xys_list:
            for from_xy, to_xy in flow_pairs:
                if (from_xy not in buffer_fan_xys) or (to_xy not in buffer_fan_xys):
                    continue

                # Find the area that both Fans of this Buffer touch, in any of their eight ways

                for area_xys in area_xys_list:
                    touch_fan_xys: list[tuple[int, int]] = list()
                    for fan_xy in buffer_fan_xys:
                        touch_xys = list(_ for _ in self.form_neighbor_xys(fan_xy) if _ in area_xys)
                        if touch_xys:
                            touch_fan_xys.append(fan_xy)

                    if len(touch_fan_xys) == 2:
                        area_edge_xys = list(_ for _ in area_xys if _ in edge_xys)
                        buffer_in_out_edges_triple = (from_xy, to_xy, area_edge_xys)
                        buffer_in_out_edges_triples.append(
                            buffer_in_out_edges_triple
                        )  # ((17, 6), [...])

        return buffer_in_out_edges_triples

    def form_side_xys_by_xy(
        self, join_xys: list[tuple[int, int]], buffer_fan_xys_list: list[list[tuple[int, int]]]
    ) -> dict[tuple[int, int], list[tuple[int, int]]]:
        """Join each Wire, Fan, Output, & Input to those at its sides, & the Fans of each Buffer"""

        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]] = dict()
        for xy in join_xys:
            x, y = xy
            side_xys = ((x + 2, y), (x, y - 1), (x - 2, y), (x, y + 1))  # East North West South

            assert xy not in side_xys_by_xy.keys(), (xy,)
            side_xys_by_xy[xy] = list(_ for _ in side_xys if _ in join_xys)

        # Join the Fans of each Buffer to each other, since a Buffer is a beefed up wire

        for buffer_fan_xys in buffer_fan_xys_list:
            for xy in buffer_fan_xys:
                for other_xy in buffer_fan_xys:
                    if (other_xy != xy) and (other_xy not in side_xys_by_xy[xy]):
                        side_xys_by_xy[xy].append(other_xy)

        return side_xys_by_xy

    def form_wire_arrow_by_xy(
        self,
        wire_xys: list[tuple[int, int]],
        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> dict[tuple[int, int], str]:
        """Pick an Arrow for each Wire that flows a way we know, as → for a Wire that flows East"""

        # Point each Wire toward the Sqaxel it flows into, else away from the one that flows into it

        arrow_by_step = {(2, 0): "→", (0, -1): "↑", (-2, 0): "←", (0, 1): "↓"}

        arrow_by_xy: dict[tuple[int, int], str] = dict()
        for wire_xy in wire_xys:
            x, y = wire_xy

            for side_xy in side_xys_by_xy[wire_xy]:
                side_x, side_y = side_xy
                flow_out = (wire_xy, side_xy)
                flow_in = (side_xy, wire_xy)

                if flow_out in flow_pairs:
                    step = (side_x - x, side_y - y)
                    arrow_by_xy[wire_xy] = arrow_by_step[step]  # replaces any Arrow of a flow in
                if (flow_in in flow_pairs) and (wire_xy not in arrow_by_xy.keys()):
                    step = (x - side_x, y - side_y)
                    arrow_by_xy[wire_xy] = arrow_by_step[step]

        return arrow_by_xy

    def form_port_arrow_by_xy(
        self,
        fan_xys: list[tuple[int, int]],
        output_xys: list[tuple[int, int]],
        input_xys: list[tuple[int, int]],
        edge_xys: list[tuple[int, int]],
        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> dict[tuple[int, int], str]:
        """Pick an Arrow for each Fan and Output that flows a way we know, and for each Input"""

        arrow_by_step = {(2, 0): "→", (0, -1): "↑", (-2, 0): "←", (0, 1): "↓"}

        arrow_by_xy: dict[tuple[int, int], str] = dict()

        # Point each Output toward the first Sqaxel it flows into, to its East, North, West, or South

        for output_xy in output_xys:
            x, y = output_xy
            for side_xy in side_xys_by_xy[output_xy]:
                side_x, side_y = side_xy
                if ((output_xy, side_xy) in flow_pairs) and (output_xy not in arrow_by_xy.keys()):
                    step = (side_x - x, side_y - y)
                    arrow_by_xy[output_xy] = arrow_by_step[step]

        # Point each Input toward the first Edge at its side, which it flows into

        for input_xy in input_xys:
            x, y = input_xy
            for step in arrow_by_step.keys():
                step_x, step_y = step
                side_xy = (x + step_x, y + step_y)
                if (side_xy in edge_xys) and (input_xy not in arrow_by_xy.keys()):
                    arrow_by_xy[input_xy] = arrow_by_step[step]

        # Point each Fan away from the Sqaxel at its side that flows into it, else toward the
        # first at its side that it flows into, when the flow comes into it through a Buffer,
        # but point no Fan that flows in at 2 or more sides, which flows out none

        tied_fan_xys = self.form_tied_fan_xys(fan_xys, flow_pairs=flow_pairs)

        for fan_xy in fan_xys:
            x, y = fan_xy

            if fan_xy in tied_fan_xys:
                continue

            for side_xy in side_xys_by_xy[fan_xy]:
                side_x, side_y = side_xy
                away_step = (x - side_x, y - side_y)
                if ((side_xy, fan_xy) in flow_pairs) and (away_step in arrow_by_step.keys()):
                    assert fan_xy not in arrow_by_xy.keys(), (fan_xy,)  # just 1 flow into a Fan
                    arrow_by_xy[fan_xy] = arrow_by_step[away_step]

            for side_xy in side_xys_by_xy[fan_xy]:
                side_x, side_y = side_xy
                toward_step = (side_x - x, side_y - y)
                if ((fan_xy, side_xy) in flow_pairs) and (toward_step in arrow_by_step.keys()):
                    if fan_xy not in arrow_by_xy.keys():
                        arrow_by_xy[fan_xy] = arrow_by_step[toward_step]

        return arrow_by_xy

    def form_flow_pairs(
        self,
        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]],
        wire_xys: list[tuple[int, int]],
        fan_xys: list[tuple[int, int]],
        output_xys: list[tuple[int, int]],
        input_xys: list[tuple[int, int]],
    ) -> list[tuple[tuple[int, int], tuple[int, int]]]:
        """List each pair of joined Sqaxels that we know flows from the first into the second"""

        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = list()

        # Flow out of each Output, and into each Input

        for output_xy in output_xys:
            for side_xy in side_xys_by_xy[output_xy]:
                self.flow_pairs_add(flow_pairs, from_xy=output_xy, to_xy=side_xy)

        for input_xy in input_xys:
            for side_xy in side_xys_by_xy[input_xy]:
                self.flow_pairs_add(flow_pairs, from_xy=side_xy, to_xy=input_xy)

        # Spread the flows, till a look at every Wire and every Fan adds no more

        length = -1
        while length < len(flow_pairs):
            length = len(flow_pairs)

            # Flow out the far side of each Wire that has 2 sides, when a flow comes in,
            # and flow in the far side, when a flow goes out

            for wire_xy in wire_xys:
                side_xys = side_xys_by_xy[wire_xy]
                if len(side_xys) == 2:
                    for near_xy, far_xy in (side_xys, side_xys[::-1]):
                        if (near_xy, wire_xy) in flow_pairs:
                            self.flow_pairs_add(flow_pairs, from_xy=wire_xy, to_xy=far_xy)
                        if (wire_xy, near_xy) in flow_pairs:
                            self.flow_pairs_add(flow_pairs, from_xy=far_xy, to_xy=wire_xy)

            # Wait to flow out of any Fan till the Wires have no more to add, so that each Fan has
            # every flow in at its sides, when it looks

            if length < len(flow_pairs):
                continue

            # Flow out every other side of each Fan, when a flow comes in at just 1 side, and
            # flow in the last side, when flows go out all the other sides, but never out of a Fan
            # with flows in at 2 or more sides, which has no single clear Input

            fan_pairs = self.form_fan_flow_pairs(
                side_xys_by_xy, fan_xys=fan_xys, flow_pairs=flow_pairs
            )
            for from_xy, to_xy in fan_pairs:
                self.flow_pairs_add(flow_pairs, from_xy=from_xy, to_xy=to_xy)

        # Flow nothing out of a Fan with flows in at 2 or more sides, though the Wires and Inputs
        # that its other sides lead to may have said so

        tied_fan_xys = self.form_tied_fan_xys(fan_xys, flow_pairs=flow_pairs)
        untied_pairs = list(
            (from_xy, to_xy) for (from_xy, to_xy) in flow_pairs if from_xy not in tied_fan_xys
        )

        return untied_pairs

    def form_fan_flow_pairs(
        self,
        side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]],
        fan_xys: list[tuple[int, int]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> list[tuple[tuple[int, int], tuple[int, int]]]:
        """List the flows to add at each Fan, from the flows now known, all looked at together"""

        fan_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = list()
        for fan_xy in fan_xys:
            side_xys = side_xys_by_xy[fan_xy]
            in_xys = list(_ for _ in side_xys if (_, fan_xy) in flow_pairs)
            out_xys = list(_ for _ in side_xys if (fan_xy, _) in flow_pairs)
            unknown_xys = list(_ for _ in side_xys if (_ not in in_xys) and (_ not in out_xys))

            if len(in_xys) == 1:
                for unknown_xy in unknown_xys:
                    out_pair = (fan_xy, unknown_xy)
                    fan_pairs.append(out_pair)
            if (not in_xys) and out_xys and (len(unknown_xys) == 1):
                in_pair = (unknown_xys[-1], fan_xy)
                fan_pairs.append(in_pair)

        return fan_pairs

    def form_tied_fan_xys(
        self,
        fan_xys: list[tuple[int, int]],
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> list[tuple[int, int]]:
        """List each Fan that flows in at 2 or more sides, so has no single clear Input"""

        to_xys = list(to_xy for (_, to_xy) in flow_pairs)
        tied_fan_xys = list(_ for _ in fan_xys if to_xys.count(_) >= 2)

        return tied_fan_xys

    def flow_pairs_add(
        self,
        flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
        from_xy: tuple[int, int],
        to_xy: tuple[int, int],
    ) -> None:
        """Add a flow from one Sqaxel into the next, but only once, and never against a flow"""

        flow_pair = (from_xy, to_xy)
        against_pair = (to_xy, from_xy)

        if (flow_pair not in flow_pairs) and (against_pair not in flow_pairs):
            flow_pairs.append(flow_pair)  # the first flow found wins, in a drawing that says both

    def form_area_xys_list(self, thick_xys: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
        """Sort the Cores & Edges into areas, each of Sqaxels that touch in any of eight ways"""

        area_xys_list: list[list[tuple[int, int]]] = list()

        spread_xys: list[tuple[int, int]] = list()  # each Sqaxel already in an area
        for thick_xy in thick_xys:
            if thick_xy in spread_xys:
                continue

            # Spread out from one Sqaxel to all it touches, and to all those touch, and so on

            area_xys = [thick_xy]

            index = 0
            while index < len(area_xys):  # till no Sqaxel of the area adds another
                area_xy = area_xys[index]
                index += 1

                for xy in self.form_neighbor_xys(area_xy):
                    if (xy in thick_xys) and (xy not in area_xys):
                        area_xys.append(xy)

            spread_xys.extend(area_xys)
            area_xys_list.append(area_xys)

        return area_xys_list

    def form_neighbor_xys(self, xy: tuple[int, int]) -> tuple[tuple[int, int], ...]:
        """List the eight Sqaxels around a Sqaxel, in its Cardinal & Intercardinal ways"""

        x, y = xy

        neighbor_xys = (
            (x - 2, y - 1),  # Northwest
            (x, y - 1),  # North
            (x + 2, y - 1),  # Northeast
            (x - 2, y),  # West
            (x + 2, y),  # East
            (x - 2, y + 1),  # Southwest
            (x, y + 1),  # South
            (x + 2, y + 1),  # Southeast
        )

        return neighbor_xys

    def form_wide_neighbor_xys(self, xy: tuple[int, int]) -> tuple[tuple[int, int], ...]:
        """List the 24 Sqaxels within 2 Sqaxels of a Sqaxel, the 5 by 5 around it less itself"""

        x, y = xy

        wide_xys: list[tuple[int, int]] = list()
        for step_y in range(-2, 3):  # by Row and then by Column, North to South
            for step_x in range(-4, 5, 2):  # a Sqaxel is 2 Columns wide
                if (step_x, step_y) != (0, 0):
                    wide_xy = (x + step_x, y + step_y)
                    wide_xys.append(wide_xy)

        assert len(wide_xys) == 24, (len(wide_xys), xy)

        wide_neighbor_xys = tuple(wide_xys)
        return wide_neighbor_xys

    def is_live_xy(
        self, write_by_xy: dict[tuple[int, int], tuple[tuple[str, ...], str]], xy: tuple[int, int]
    ) -> bool:
        """Say if the Cell at this Column & Row holds a Space written in Reverse"""

        assert litpyglass.REVERSE_SGR_PS7 == "\033[" "7m"

        # Say no for a Cell never written, as for a Cell off the Screen

        if xy not in write_by_xy.keys():
            return False

        # Say yes only for a Cell written with Reverse in force

        cell_styles, cell_text = write_by_xy[xy]
        is_live = (cell_text == " ") and (litpyglass.REVERSE_SGR_PS7 in cell_styles)
        return is_live


@dataclasses.dataclass(order=True, frozen=True, kw_only=True)
class SqaxelsReading:
    """Hold the Sqaxels of a drawing as Cores, Edges, Fans, Pins, & more, and its flows"""

    core_xys: list[tuple[int, int]]  # each Sqaxel, live or dead, that 8 live Sqaxels surround
    edge_xys: list[tuple[int, int]]  # each live Sqaxel beside a Core or in a live 2 by 2
    fan_xys: list[tuple[int, int]]  # each that joins wires, at 3 or more of its 4 sides
    pin_xys: list[tuple[int, int]]  # each with at most 1 live Sqaxel around it

    wire_xys: list[tuple[int, int]]  # each live Sqaxel left, that is none of the kinds below
    input_xys: list[tuple[int, int]]  # each left with an Edge at its side, and 2 or fewer around
    gate_output_xys: list[tuple[int, int]]  # each left with 3 or more Edges around, at no Buffer
    buffer_fan_xys: list[tuple[int, int]]  # each of the 2 at the sides of a Buffer
    inverting_fan_xys_list: list[list[tuple[int, int]]]  # the 2 of each Buffer with a dead Core

    gate_quads: list[tuple[str, list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]]]]
    # ('And', its Inputs, its Outputs, its Edges) for each Gate of 2 or more Inputs with a dead Core,
    # else 'Or', and 'Inverter' for each Gate of 1 Input with a dead Core, else 'Buffer'

    buffer_in_out_edges_triples: list[tuple[tuple[int, int], tuple[int, int], list[tuple[int, int]]]]
    # (the Fan it flows in from, the Fan it flows out into, its Edges) for each Buffer that flows
    # a way we know

    side_xys_by_xy: dict[tuple[int, int], list[tuple[int, int]]]  # (9, 5): [(11, 5), (9, 6)]
    flow_pairs: list[tuple[tuple[int, int], tuple[int, int]]]  # ((9, 5), (11, 5)) flows East


# ⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people


#
# Run from the Shell Command Line, if not imported
#

if __name__ == "__main__":
    main()


# todo: much too quiet at:  rm -fr io.typescript && pylitglass/sqaxels.py --


# 3456789_123456789_123456789_123456789 123456789_123456789_123456789_123456789 123456789_123456789

# posted as:  https://github.com/pelavarre/pylitfun/blob/main/pylitglass/litpyglass.py
# copied from:  git clone https://github.com/pelavarre/pylitfun.git
