# Specs of litpyglass.py

Each section is one Spec. Its first line says what it covers, `We meet spec as tested by` names the Tests in tests.py that prove it, and a Measured line, when there is one, comes last and says which items it measures.

## § 1 TerminalBoss

```
Spec of TerminalBoss, and how it chooses TCSADRAIN vs TCSAFLUSH in its __enter__ and __exit__.

Choice: Keep TCSADRAIN at Enter and at Exit of TerminalBoss.

    Enter keeps the Keyboard Input typed before launch.

    Exit leaves the Keyboard Input the person typed during the run for the next Terminal App to
    read.

    TCSAFLUSH would destroy the Input without a backup and without a trace.

We meet spec as tested by _try_terminal_boss_, _try_terminal_boss_return_, and
_try_terminal_boss_farewell_:

    1. Save the Terminal attributes once at Enter, then call tty.setraw with TCSADRAIN, so queued
       Output leaves, but Input already typed stays to be read. With a Farewell, call tty.setcbreak
       at Enter and not tty.setraw, so ⌃C ⌃Z ⌃\ still signal. Expect queued Strikes of the Return
       Key to arrive as ⌃J, until tty.setraw makes new Strikes arrive as ⌃M.

    2. At Enter on Input that is not a Terminal, save a stand-in list, and touch no termios.

    3. At Enter when already entered, change nothing, and return the same TerminalBoss.

    4. At Exit, restore the saved attributes with TCSADRAIN, so Input not yet read stays for the
       next Terminal App to read.

    5. At Exit when not entered, change nothing. At Exit, clear the save, so the next Enter saves
       afresh.

    6. At Enter and at Exit, flush the Output written so far, before tty.setraw or
       termios.tcsetattr.

    7. At Exit, write the Farewell Bytes, flushed, before restoring the saved attributes.

    8. Call tty.setraw in tty_setraw_before_farewell, so ⌃C ⌃Z ⌃\ stop signalling.

    9. Fail an assert when tty_setraw_before_farewell runs on a Terminal before Enter, and fail an
       assert when it runs without a Farewell. Do nothing at all on Input that is not a Terminal.

We meet spec as tested by _try_boss_writes_ and _try_input_file_:

    10. Start .obk and .typescript empty. Keep in .obk every Byte the Boss writes, the Asks too, each
        with its Nanos. Keep in .typescript every Byte the Boss writes but the Asks.

    11. In str_write, encode the Text in the encoding the Output takes, such as Latin-1 when the
        Output is Latin-1, so the Bytes kept are the Bytes the Terminal gets. Then take one Nanos,
        and write the Text with nothing added to end the last Line of the Text. Keep the Bytes in
        .obk with that one Nanos, and in .typescript. Keep nothing, and write nothing, for a Text
        that will not encode.

    12. In str_print, call str_write for the Text and the end of its Line. Fail an assert unless the
        Boss is entered, and end the Line as "\r\n", since then the Terminal adds no "\r" to a "\n".

    13. Say str_print for a Line inside the With. Say str_write when nothing is to be added to end
        the last Line of the Text, as in a Prompt that stays on its Line. Say a plain print for a
        Line before the With or after it, and keep its Bytes in no file, neither in .obk nor in
        .typescript, since the Boss never sees it.

    14. In bytes_write_flush, take one Nanos, flush, write the Bytes, and flush. Then keep the
        Bytes in .obk with that Nanos, and in .typescript.

    15. In asks_write_flush, write exactly as bytes_write_flush does, and keep the Bytes in .obk
        only, never in .typescript, since an Ask replayed from a Typescript would make the
        Terminal reply.

    16. In _bytes_write_flush_, flush, write the Bytes, and flush, and keep nothing.

    17. In typescript_write_file, write the Bytes of .typescript, unchanged, into the file at the
        path given, and replace any older file. Write an empty file when the Boss wrote nothing.

We meet spec as tested by _try_terminal_boss_keeps_input_ and _try_input_file_:

    18. Start .ibk empty. Keep in .ibk every Byte read through the TerminalBoss, Typeahead Bytes
        too, each Byte once and each with its Nanos.

    19. In read_one_byte_if, take one Nanos after the read returns. Keep the Input, or b'' at
        End-of-Input, in .ibk with that one Nanos.

    20. In read_some_bytes_if, take one Nanos after the burst is read. Keep the Input, or b'' at
        End-of-Input, in .ibk with that one Nanos.

    21. In _read_one_byte_if_, read one Byte and keep nothing, so read_some_bytes_if keeps a burst
        once and not Byte by Byte.

Measured 24/Oct/2026 on a macOS pty, 2 runs each, 'ab' typed before Enter and 'xy' inside, for the
Choice:

    TCSADRAIN, our choice:    Enter keeps 'ab'        Exit leaves 'xy' for the next program
    TCSAFLUSH, not chosen:    Enter drops 'ab'        Exit drops 'xy'
```

## § 2 TerminalByteFrame

```
Spec of TerminalByteFrame.take_data_if.

Bytes go in, and the Frame closes, stays open, or bounces back the Bytes it won't take.

We meet spec as tested by _try_terminal_byte_frame_ and its helpers:

    1. Leave an empty Frame open. Bounce every Byte offered to a closed Frame, and leave the Frame
       as it was after any bounce.

    2. Leave each Head of the Headbook open: ⎋ ⎋⎋ ⎋⎋⇧O ⎋⎋[ ⎋⇧O ⎋[ ⎋[⇧M and ⎋]. Bounce a 3rd ⎋ from
       ⎋⎋.

    3. Leave each Start of any UTF-8 Encoding open, and start it with exactly C2..F4.

    4. Close alone on a Control Byte, or a Char Unprintable by itself, or 1 to 4 Undecodable Bytes.

    5. Close Esc ⎋ on a Printable or Control Tail, and close Ss3 ⎋O on a Printable or Control Tail.

    6. Close Csi ⎋[ on a Multi-Byte Char, and bounce ⎋ and Tab and Undecodable Bytes.

    7. Close a Csi Frame on its Tail:  ⎋[⇧A  ⎋⎋[⇧A  ⎋[1⇧M  ⎋[3;5⇧H  and on the ⎋[ q ending in b" q",
       and close b'\033[201~' as _END_PASTE_.

    8. Leave Mouse ⎋[⇧M open, since ⎋[⇧M{b}{x}{y} could be a Frame of 6 Bytes, and then take 6 Bytes
       undecoded and bounce the rest.

    9. Leave Osc ⎋] open until Bel or ⎋\ closes it, and bounce Tab, ⎋ before a Multi-Byte Char, and
       before itself again.

    10. Leave Text open, and bounce 1 to 4 Unprintable Bytes after it.

    11. Keep a Frame open past a Printable Char that would close it, when a Combining Mark is
        already fetched,  ⎋j́  ⎋⎋j́  ⎋⇧Oj́  ⎋[j́  ⎋[1;5j́, then close on the Mark. Close Tab and
        ⎋Tab and raw ⎋[M anyway, while Text and Osc stay open and take the Mark.

    12. Speak each Byte as given in str(Frame), and end it in ' +' while the Frame is open.

    13. Close a Csi Frame on a printable Final Char from outside 7-bit US Ascii, such as ⎋[↗ or
        ⎋[1;2↗ or ⎋[€, though no public standard names these, and nothing here sends them yet.
```

## § 3 TerminalFrameDecoder

```
Spec of TerminalFrameDecoder.bytes_to_yx_or_hw_reply_else.

We meet spec as tested by _try_terminal_frame_decoder_:

    1. Decode the Frame ⎋[5;7⇧R, the Reply to the Ask ⎋[6N, as ("YX", 5, 7), Row Number then
       Column Number.

    2. Decode the Frame ⎋[8;24;80T, the Reply to the Ask ⎋[18T, as ("HW", 24, 80), Row Height
       then Column Width.

    3. Decode any other Frame as None, such as the Arrow ⎋[⇧A, or a Reply with a ⎋ stuck on its
       front, or two Replies as one Frame, or a Reply with too few Ints, or an empty Int, or no
       Bytes.

    4. Fail an assert on a Frame shaped like a Reply but with a 0 Int, since it is no other Frame,
       and since Rows, Columns, Row Numbers, and Column Numbers all count from 1.

    5. Decode a Reply whose Ints start with 0s, such as ⎋[007;5⇧R, as ("YX", 7, 5).
```

## § 4 TerminalFrameTaker

```
Spec of TerminalFrameTaker.is_quitting_frames.

We meet spec as tested by _try_is_quitting_frames_:

    1. Quit on the triple of ⏎ ⏎ ⏎.

    2. Do not quit on the pair of ⏎ ⏎.

    3. Quit on the triple of ⎋[ ⎋[ ⎋[, since the 2 Frames Taken and the 3rd still Open are the same
       Frame.

    4. Do not quit on the triple of ⎋ ⎋ ⎋, since the 2nd ⎋ joins the 1st in the Frame ⎋⎋ and the 3rd
       bounces. Show ⎋⎋ '' b'\033\033' + on the screen the moment the 2nd ⎋ arrives.

    5. Quit on the triple of ⎋⎋ ⎋⎋ ⎋⎋, and on 6 ⎋ struck 150 ms apart, since those join in pairs as
       3 Frames.

    6. Do not quit on the triple of x x x, since repeated Text never quits.

    7. Do not quit on the triple of ⏎ ⏎ ⏎ pasted, or struck all at once, and show 3 closed Frames,
       each ⏎ '' b'\r', since they are under 100 ms apart, so pasting blank lines is safe.

Items 1 to 7 measured 24/Oct/2026 on a macOS pty running --egg=strikes, with the strikes 150 ms
apart.

We meet spec as tested by _try_terminal_boss_keeps_input_:

    8. Build the TerminalFrameTaker with its TerminalBoss, and read the Bytes and their Nanos from
       the Input Keeper of that Boss.

We meet spec as tested by _try_frame_reader_tilt_:

    9. Take the Open Frame as closed, with tilt_open_frame_if, when it holds just ⎋[⇧M. Leave any
       other Open Frame open.

We meet spec as tested by _try_is_quitting_stalwarts_:

    10. Take each Stalwart as a Regex of Bytes. Never quit on a Frame that a Stalwart matches in
        full, from its first Byte to its last, such as ⎋[7D by "\033\[[0-9]*d". Do quit on a Frame
        that a Stalwart matches only in part.
```

```
Spec of is_quitting_shape.

We meet spec as tested by _try_is_quitting_shape_:

    1. Make the quitting shape of three same Bytes, each 100 ms or more after the one before, all
       within 3 s. Do not make it of two Bytes, nor of Bytes under 100 ms apart.

    2. Give the same answer for a list or a tuple of (Nanos, Bytes) pairs.
```

## § 5 TerminalFrameReader

```
Spec of TerminalFrameReader.take_frames_and_yield_each.

We meet spec as tested by _try_frame_reader_quits_midbatch_, _try_frame_reader_nanobytes_,
_try_frame_reader_peek_, and _try_frame_reader_tilt_:

    1. Leave the third Taken Frame of one read for the next pass, when a Caller quits after the
       second of three.

    2. Yield that third Taken Frame first in the next pass, before the Open Frame and before any
       further read.

    3. Give each Taken Frame with one (Nanos waited, Byte read) pair for each of its Bytes, in
       order, in a tuple, so that no Caller changes what the Reader keeps. Make the Nanos waited 0
       for every Byte of a read but the first.

    4. Build the Reader with its TerminalBoss, and read every Byte of its Frames through that Boss.

    5. Peek at the Bytes of the same read that follow each Byte taken. When they begin a Char of 1 to
       4 Bytes that is a Combining Mark, of Category Mn, Mc, or Me, keep the Frame open for it, as
       § 3 item 11 says. Close the Frame at once when the Char is no Mark, and when the Mark comes
       in a later read.

    6. Close a ⎋[⇧M as the Csi Frame ⎋[⇧M with no Pn, when its ⇧M comes alone in its read and 10 ms
       or more after the Byte before it. Leave it open for {b}{x}{y} when Bytes follow the ⇧M in the
       same read, when the ⇧M comes faster, and always while Typeahead waits.
```

## § 6 KeyboardDecoder

```
Spec of KeyboardDecoder._burst_bytes_to_key_caps_if_ and .nanobytes_to_key_caps_if.

The Bytes of one burst go in, and the Key Caps struck to send them come out, else an Empty Str.

We meet spec as tested by _try_keyboard_decoder_:

    1. Give Empty Str out for nothing in, and for an Undecodable Byte, a lone Combining Mark, and 2
       Combining Marks on 1 Char. Give Empty Str out for a Letter under a Combining Mark that no
       Key sends: q + Acute, p + Tilde, x + Diaeresis, j + Grave, and ĵ. Give Empty Str out for
       e + Acute as 2 Chars, since ⌥E E sends é as 1 Char, and for ˆ + j + Acute, since ⌥I J sends
       ˆj and then no Key sends the Acute alone.

    2. Give a Control Byte its Key Cap: ⇥ for Tab, ⏎ for Return, ⌃A for b'\001', ⎋ for b'\033'.

    3. Give a closed Csi or Ss3 Frame its Key Cap: ↑, ⇧→, F1.

    4. Give a Frame still open the Keys struck so far: b'\033[' gives ⎋[, b'\033[1' gives ⎋ [ 1,
       since no Chord sends those Bytes, and a Frame closed by b'a' gives ⎋ [ A.

    5. Give Printable Chars their Key Cap: ␢ J ⇧J, and give a Paste of b'ABC' ⇧A ⇧B ⇧C, and of aå
       A ⌥A.

    6. Give a Dead Key Echo the Option Chord: è é ê ñ ë give ⌥`E ⌥EE ⌥IE ⌥NN ⌥UE, É gives ⌥E⇧E,
       j + Acute gives ⌥EJ, J + Acute gives ⌥E⇧J, ´ gives ⌥⇧E.

    7. Pick one reading where several Key Chords send the same Bytes: F6 over ⌥F1 and ⎋F1, F12 over
       ⌥F7 and ⎋F7, ⇧F5 over ⌥F8 and ⎋F8, ⎋⌃P over ⎋⇧F1 .. ⎋⌃⇧F12.

    8. Give b'\033[22~' ⎋ [ 2 2 ⇧~, since no F Key sends 22 (F10 sends 21 and F11 sends 23).

    9. Give b'\033[23~' ⌥F6, since macOS Mission Control often steals F11.

    10. Assert in litpyglass.py, as it loads, that the three tables of Dead Keys speak of the same
        five: ⌥` ⌥E ⌥I ⌥N ⌥U. Assert that 5 Dead Keys before 52 Letters, 10 Digits, and 32 Punctuation Marks make 470 pairs.

    11. Name the Frames b'\033[5~' b'\033[6~' b'\033[F' b'\033[H' as the Key Caps ⇧Fn↑ ⇧Fn↓ ⇧Fn→
        ⇧Fn←, in that order, as macOS Terminal sends them.

    12. Name the ⌥ Dead Key, when its Accent comes ahead of a Letter A..Z or a..z that it does not
        accent: ˆp gives ⌥I P, and `p ´q ˜p ¨x ˆP give ⌥` P, ⌥E Q, ⌥N P, ⌥U X, ⌥I ⇧P. Name 210 such
        pairs of Accent and Letter, as the U.S. Layout of macOS sends them. Name 210 more pairs of
        Accent and Digit or Punctuation Mark, such as `- ´_ ˆ1 ˜~ ¨`, giving ⌥` - ⌥E ⇧_ ⌥I 1 ⌥N ⇧~
        ⌥U `.

    13. Name the ⌥⇧ Chord of the Accent, when no Dead Key sends the pair: ˆe gives ⌥⇧I E since ⌥I E
        sends ê, ´j gives ⌥⇧E J since ⌥E J sends j before a Combining Acute Accent, and ˆ before a
        Space, itself, or a Letter under a Dead Key's own Mark stays ⌥⇧I, as in ˜Ï giving
        ⌥⇧N ⌥U⇧I.

We meet spec as tested by _try_keyboard_decoder_bursts_ and _try_frame_print_:

    14. Take (Nanos waited, Byte read) pairs in. Cut Text into bursts, before each Char whose last
        Byte came 10 ms or more after the Char before, adding up the waits of its Bytes. Name each
        burst, and join the names with a Space: ˆp gives ⌥I P when the p waited less than 10 ms, and
        ⌥⇧I P when it waited 10 ms. Likewise j + Acute gives ⌥EJ when the Acute waited less than
        10 ms, and Empty Str when it waited 10 ms, since no Key sends a lone Combining Mark.

    15. Cut no Char in two, no matter how slowly its Bytes came, and cut no Frame that is not all
        Printable Text: ⎋ [ ⇧A struck slowly still gives ↑.

    16. Give Empty Str out for no pairs in, and for Text with a burst that has no name, such as a
        Combining Mark that came slowly.

    17. Name each Frame burst by burst in --egg=frames, and in every Strike of the InputStrikeTaker,
        Open or Taken: ˆp of one read gives ⌥I P, and ˆ and p of two reads 20 ms apart give ⌥⇧I P.
        Likewise j + Acute of one read gives ⌥EJ, and of two reads 20 ms apart gives Empty Str.

Measured, items 12 to 14 and 17: at macOS Terminal, the p of ⌥I P came less than 1 ms after its
Accent, and the p of ⌥⇧I then P struck fast came 320 ms to 333 ms after, in four tries.
```

## § 7 InputStrikeTaker

```
Spec of InputStrikeTaker.pull_yx_hw_from_ts_else, .take_input_strikes_and_yield_each_placed, and
.take_input_strikes_and_yield_each.

We meet spec as tested by _try_placed_input_strikes_, _try_pull_ends_without_replies_,
_try_intercardinal_strikes_, _try_intercardinal_joins_, _try_intercardinal_ahead_, and
_try_intercardinal_splits_:

    1. On a Terminal, place each Strike at column_x 7, x_max 80, x_width 81, row_y 5, and y_height
       24, given the Replies ⎋[5;7⇧R and ⎋[8;24;81T: take Columns from the Cursor X and the Screen
       W, Rows from the Cursor Y and the Screen H, and act as 80 for the odd Width W+1.

    2. Queue the Strike typed before the Replies come, and then give it that same Place, as for each
       Strike typed after.

    3. Take each Reply as the Reply to our Ask, and do not yield it as a Strike. Let a later Reply
       of the same kind, such as a second ⎋[9;9⇧R pasted before the Size Reply, replace the
       earlier.

    4. Off a Terminal, ask nothing, and require both Replies in the Input, in either order, before
       any Strike takes its Place.

    5. When Input ends, or ⌃D quits the wait, before both Replies have come, write "Input ended
       before Y X H W replies to ⎋[6N and ⎋[18T" and exit 1, on a Terminal or off one.

    6. Take as a Cardinal Arrow each Taken Strike whose Key Caps are zero or more of ⎋ ⌃ ⌥ ⇧ ⌘ Fn
       and then one of ← ↑ → ↓, such as ← or ⇧← or ⌥↑ or ⎋⇧→ or ⇧Fn↑.

    7. Join two Cardinal Arrows on different axes into one Intercardinal Arrow Strike, whether
       Shifted or not, when the second is available soon: its Bytes came in the same read as the
       first, or come in the very next read within the wait of item 14. Join them in either order of
       arrival, such as ↑ → and → ↑ both joined as ↗, and ⇧← ↑ joined as ⇧↖, and ⇧Fn↑ → joined as ⇧Fn↗.

    8. Give a joined Strike the Key Caps of every Shift of both Arrows, each once, in the order ⎋
       ⌃ ⌥ ⇧ ⌘ Fn, and then the diagonal ↖ ↗ ↘ ↙, such as ⇧← with ↑ giving ⇧↖, and ⌥↑ with ⇧→
       giving ⌥⇧↗, or the pair ↑↓ or →←, such as ⌥↑ with ⇧↓ giving ⌥⇧↑↓.

    9. Give a joined Strike the two Frames of its Arrows, in the order they arrived. Give it their
       Bytes catenated, such as ↑ then → giving ⎋[A⎋[C, and → then ↑ giving ⎋[C⎋[A, both with the
       Key Caps ↗. So one Intercardinal Arrow has two Frames, and ⇧← then ↑ gives ⎋[1;2D⎋[A.

    10. Join two Cardinal Arrows opposite on one axis, such as ↑ ↓ or ⇧← ⇧→ or ⇧Fn↑ ⇧Fn↓, into one
        Strike with the Key Caps ↑↓ or →←, in either order of arrival, and spell ↑↓ with ↑ first
        and →← with → first, such as ↓ ↑ joined as ↑↓, and ⇧← ⇧→ joined as ⇧→←. Give it its two
        Frames in the order they arrived, such as ⎋[B⎋[A. Do not join one Arrow twice, such as
        ↑ ↑ or ⇧← ←, nor an Arrow with a Strike that is no Cardinal Arrow, such as ⇧A.

    11. When arrow_wait_nanos is above 0, hold the first Arrow, and peek once, at the first empty
        Open Frame after it, to ask if a first Byte is available. Wait for one at most
        arrow_wait_nanos. Yield the held Arrow unjoined when no Byte is available by then, and
        likewise when the next read brings anything but a whole second Arrow that joins. When
        arrow_wait_nanos is 0, hold nothing, peek never, and join nothing: yield each Strike as it
        comes, whether two Arrows arrive in one read, in two reads, or in Typeahead.

    12. Yield a held Arrow before the Strike that ends the hold, and when Input ends. Yield a Strike
        for each empty Open Frame as ever, one before each read, even while holding an Arrow.

    13. Join Arrows typed ahead by --typeahead as if all the Typeahead were available at once,
        though each Byte arrives alone: ⎋[A⎋[C gives ↗. While holding an Arrow, and while Typeahead
        Bytes remain, read on past each Open Frame, empty or not, without asking if a Byte is
        available, and yield a Strike for it as ever. Once the Typeahead runs dry, apply the rules
        above: yield a lone Arrow after the peek says no, and give up at once on a partial Frame.
        Never wait on Typeahead, whatever arrow_wait_nanos says.

    14. Take the wait of item 11 from the constructor, as arrow_wait_nanos, an int of 0 or more,
        with no default, so each caller spells it. Refuse a negative wait, with the value in the
        message.
```

## § 8 GlassWorker

```
Spec of GlassWorker, the demos that --egg= picks. The Tests of the Skater read the Screen back
through a Screen replay, and _try_screen_replay_ is the Test of that replay.

We meet spec as tested by _try_strikes_spill_, running --egg=strikes on a macOS pty:

    1. Leave no unread Input when nothing is struck after the 3rd ⏎.

    2. Leave Keys struck 150 ms after the 3rd ⏎ as unread Input for the next program to read.

We meet spec as tested by _try_skater_quits_, _try_skater_entry_, _try_skater_edge_,
_try_skater_fuzz_, and _try_skater_launch_edge_, running --egg=skater on a macOS pty:

    3. At Launch on a Terminal, write the Asks ⎋[6N and ⎋[18T, and wait however long it takes
       for both Replies.

    4. While waiting, let ⌃C ⌃Z ⌃\ still signal, and let ⌃D end Input with a brief complaint and
       exit 1.

    5. Keep the keys typed before the Replies come, and let them take effect once both Replies have
       come.

    6. At Launch off a Terminal, write no Asks and take the Replies from the Input, else write
       the same complaint as on a Terminal and exit 1.

    7. At Launch, once both Replies have come, revert the Text Styles and show the Real Cursor.
       Step the Cursor West by Backspaces only as far as a Pair of 2 Columns needs, so that it sits
       at or West of Column x_max less 1, and move nowhere else. Assert that a Pair then fits at the
       Cursor. Item 9 says when to hide it and show it again.

    8. At Launch, take ⌃C ⌃Z ⌃\ as Input and not as Signals, once both Replies have come.

    9. On each Cardinal Arrow, bare or Shifted, write a Reverse Pair of Spaces into the Base Layer
       where the Cursor was, then move the Cursor: → and ← move 2 Columns, and ↑ and ↓ move 1 Row.
       Write a visible Prompt at nearly every input into the Top Layer, never into the Base Layer:
       the Cursor, the X and O, and the Digits. A later Prompt in the same Cell replaces the earlier.
       Undo the write through the Top Layer when an Arrow moves the Cursor and at Quit, and let it
       stand otherwise. Before each Undo, if the Top Layer holds one lone Char, forget it and do not
       undo it, since Undo guesses nothing of a Cell the Base Layer never wrote. The next Reverse
       Pair covers it at an Arrow, and it stays at Quit. While the Cursor sits on a Cell already
       written, write a Plain Pair of Spaces over it into the Top Layer, and hide the Real Cursor.
       Otherwise show the Real Cursor. Do ask to show the Real Cursor at exit.

    10. On each Intercardinal Arrow, bare or Shifted, write the same Reverse Pair, then move the
        Cursor 1 Row and 2 Columns, such as ↗ moving 1 Row up and 2 Columns East. At an edge,
        settle for the half of the move that fits, so as to make a visible change: ↗ on the top
        Row moves as →, and ↗ at the East edge moves as ↑. Bounce to the opposite Arrow only when
        neither half fits, such as ↗ in the top East corner moving as ↙.
        Write the same Reverse Pair for ↑↓ and →← too, and leave the Cursor on it, since the two
        Arrows cancel.

    11. Move on every Shifted Arrow, Cardinal or joined, as its bare Arrow moves, such as ⇧← moving
        as ←, and ⌥⇧↗ moving as ↗. Never quit on a Shifted Cardinal Arrow: the stalwarts are ← ↑ → ↓
        and ⇧← ⇧→ ⌥← ⌥→ ⌥↑ ⌥↓ ⎋⇧← ⎋⇧→ ⇧Fn↑ ⇧Fn↓ ⇧Fn→ ⇧Fn←, each by a Regex of its Bytes.

    12. On a Screen 20 or 21 Columns wide, fill the Row with → to Column 20 and then bounce back off
        the East edge. Never write Column 21, and never wrap to the next Row. Bounce likewise off
        each other edge, each of ↑ ↓ ← → to its opposite.

    13. Cycle the Prompt through the Digits 1234567890 with each Byte of an Open Frame, in the Top
        Layer. Such as ⎋ shows 1, and ⎋[ shows 2, and ⎋[ after a Taken Frame of 1 Byte shows 3, and
        an Open Frame of 10 or 20 Bytes shows 0.

    14. Reset the count of Bytes to 0 at a Taken Arrow Frame, so ⎋[ shows 2 again after it.

    15. Draw X, then O, then X again, in the Top Layer, in the left Cell of the Cursor's pair of
        Spaces, for each Taken Frame that is no Arrow. Such as ⏎ ⏎ shows X then O, and x then →
        shows X before the move.

    16. Quit on the triple of ⏎ ⏎ ⏎ struck 150 ms apart, as --egg=strikes does.

    17. Do not quit on the pair of ⏎ ⏎.

    18. Do not quit on the triple of ⏎ ⏎ ⏎ pasted, or struck all at once.

    19. Do not quit on the triple of → → →, nor on the triples of ↑ ← ↓, nor on the triples of ⇧→
        ⌥↑ or ⎋⇧←, or any other Shifted Arrow, since an Arrow moves the Cursor.

    20. Do not quit on the triple of ↓ → struck together, since each pair is one Intercardinal Arrow
        that moves the Cursor.

    21. At Quit, at the last moment, undo the write through the Top Layer, then revert the Text
        Styles, show the Real Cursor, and park it at the leftmost Column of the next-to-last Row.
        Leave the Base Layer as the Arrows wrote it. Before any Arrow, leave only a lone last
        Prompt Char, if any.

We meet spec as tested by _try_frame_print_, running --egg=frames:

    22. Print a Frame's Bytes after "=", each Byte after the Nanos it waited. Print the first wait
        even when 0ns, and print each later wait only when more than 0ns.

We meet spec as tested by _try_boss_writes_ and _try_output_routes_:

    23. Write the Asks of item 3 by asks_write_flush, after flushing the Output written before
        them, so they leave at once and never wait in a buffer.

    24. Inside the With, write every Byte through the TerminalBoss, never around it by a print or a
        write of its own. Before the With and after it, print plainly, never through the Boss, as
        the three prints of the help do. Keep no Byte of a plain print in the Output or the
        Typescript.

We meet spec as tested by _try_input_file_, running every --egg= off a Terminal:

    25. In every egg, form the TerminalBoss in the line of its With, `with TerminalBoss(...) as
        tb:`, print through it inside, and return only the Boss, which holds the Input Keeper and
        the Output Keeper. Give frame_print the Boss as tb=. Print the first Lines, in the eggs
        that print any, by a plain print before the With, so they end as "\n" and stay out of the
        Output and the Typescript. Show them on the Screen all the same.

    26. In --egg=nanos, count the first wait from the Nanos taken at the start of the With, since no
        Input has come yet and the Output holds nothing.

We meet spec as tested by _try_arrow_wait_:

    27. In --egg=strikes and in --egg=skater, wait up to 99 ms for a second Arrow, since the second
        Arrow of two struck together came within 50 ms in 69 of 69 strikes measured on a Terminal,
        and Google Cloud Shell commonly exceeds the ~82..84 ms of a MacBook repeated Key for Keys
        mashed together.

We meet spec as tested by _try_skater_quits_, running --egg=skater on a macOS pty:

    28. In --egg=skater, undo the Prompts, then write as struck each ⎋[⇧L that inserts Rows at the
        Cursor and each ⎋[⇧M that deletes them, of any Pn, and leave the Cursor where it is. Take
        each as no Strike toward the quit. Take a ⎋[⇧M as Delete Row when its ⇧M comes alone in
        its read, 10 ms or more after the Byte before it, never as the head of a ⎋[⇧M{b}{x}{y}
        Mouse report. After it, show the Real Cursor, or hide it under a Plain Pair over a written
        Cell, as after an Arrow.

Items 1 and 2 measured 24/Oct/2026 on a macOS pty running --egg=strikes, with the 3 ⏎ 150 ms apart.
```

## § 9 main

```
Spec of the --typeahead flag of litpyglass.py, from the flag down into TerminalBoss.

We meet spec as tested by _try_typeahead_:

    1. Quit on the flag --typeahead of ⏎ ⏎ ⏎, since each ⏎ comes 150 ms after the last.

We meet spec as tested by _try_terminal_boss_typeahead_ and _try_terminal_boss_chunks_:

    2. Read Typeahead Bytes as if the Terminal sent them, but only after 150 ms in which the
       Terminal sends nothing, so a Byte the Terminal already sent comes first.

    3. While Typeahead is waiting, answer yes to asking if a Byte is coming. Wait up to 150 ms for
       the Terminal to speak first, or only as long as the caller will wait, when that is less.

    4. Read each Typeahead Byte alone, never as if pasted as a burst.

Item 1 measured 24/Oct/2026 on a macOS pty running --egg=strikes, with no key struck.
```

```
Spec of the Files that main writes at the end of an egg run.

We meet spec as tested by _try_input_file_, running every --egg= off a Terminal, and running no
args and --egg=skater off a Terminal with no Replies, and as tested by _try_typescript_files_,
running --egg=skater and --egg=strikes on a macOS pty:

    1. At the end of an egg run, write every Input Byte that the Boss kept, with its Nanos, to
       i.jsonl in the current directory. Write a first line ["Nanos", "Bytes"], then one [Nanos, Byte] line per Byte, in
       the order the Bytes arrived, the Byte as an Int and the Nanos counted from a zero shared with
       o.jsonl, so the first Nanos across both files is 0. End each line with "\n".

    2. Write every Byte written through the TerminalBoss, the Asks too, to o.jsonl in the
       same line format. Take the Nanos from just before the write, and give the Bytes of one write
       the one Nanos. Write no Byte of a plain print outside the With, such as the first Lines of
       an egg, or the last empty Line that main prints.

    3. Write every Byte written through the TerminalBoss except the Asks to o.typescript, unchanged
       and in order, so that cat o.typescript draws the same Screen as the run did inside the With
       and types nothing into the Shell. Write no Byte of a plain print outside the With.

    4. Replace any older file of those three names.

    5. Cope with an egg that read no Input, or wrote no Output, or neither: write only the first
       line into i.jsonl or o.jsonl for no Bytes, and write an empty o.typescript for no Output.

    6. Count the Nanos of both files from the earlier of the first Nanos kept in the Input Keeper
       and the first Nanos kept in the Output Keeper. Count from 0 when neither kept any.

    7. In pairs_write_file, assert in the one loop over the Bytes that no Nanos is less than the
       zero given, so a Nanos never counts below 0. Do that before opening the file, so a refusal
       leaves any older file as it was. Assert too that Bytes and Nanos agree in count.

    8. Write the three files after the egg returns, and after the last empty Line that main prints
       by a plain print, which the three files never hold.

    9. Write no file for the help, nor when the egg exits before it returns, such as exit 1 for
       Input that ended before the Replies.
```

## § 10 TerminalLayer and TerminalShadow

```
Spec of TerminalLayer.

We meet spec as tested by _try_shadow_layer_, _try_shadow_writes_, _try_shadow_chops_,
_try_shadow_row_leap_, _try_shadow_column_leap_, _try_shadow_yx_leap_, _try_shadow_insert_row_,
_try_shadow_delete_row_, _try_shadow_insert_chars_, _try_shadow_delete_chars_, and
_try_shadow_dump_:

    1. Give a Layer its own .place, .text_styles, and .write_by_xy, and write no Byte anywhere from
       it.

    2. Start a new Layer with a copy of the Place and the Text Styles of the Layer it is made from,
       and with no Writes.

    3. Keep each Printable Char written into a Layer at the (Column, Row) it lands on, with the Text
       Styles in force then, and let a later write there replace it.

    4. Keep nothing for a Move or a Backspace, but steer where the next Char lands. Keep nothing and
       steer nothing for hiding or showing the Cursor, ⎋[⇧?25L or ⎋[⇧?25H, and for a Bell "\a",
       so a dump of a Layer never holds a Bell. Fail an assert on any other Control, not silently,
       and on a Line Feed "\n" too: skip no Char of the Str. Leap to a Row on ⎋[D, as item 14 says,
       and to a Column on ⎋[⇧G, as item 15 says. Insert a Row at the Cursor on ⎋[⇧L, as item 16
       says, and delete one on ⎋[⇧M, as item 17 says. Leap to a Row and a Column on ⎋[⇧H, as item 18
       says. Insert Chars at the Cursor on ⎋[⇧@, as item 20 says, and delete them on ⎋[⇧P, as item
       21 says.

    5. Start the Text Styles in force over at ⎋[M, and carry them to the next write. Join them once
       on ⎋[7M however often said. Join a Background Color on ⎋[48;5;62M, of any decimal number,
       and let a later Background Color take the place of an earlier one. Fail an assert on any
       other SGR, such as ⎋[27M or ⎋[1M, not silently.

    6. Act as W for an odd Width W+1, though it is real, since a Square Pixel is 2 Columns wide and
       cannot fit in Column W+1: write no Char into Column W+1, though let the Cursor wait there.
       Judge the wait to wrap by the real Width W+1.

    7. Write only inside the rectangle of Height by x_max: refuse a Char that would land outside it,
       even if the Cursor then moves back inside.

    8. Chop a Move or a Backspace at each of the four edges of the Screen, as macOS Terminal does:
       the Cursor stays at the edge, and a Pn of 32100 stops there. Take a Pn of 0 as 1, so ⎋[0⇧A
       moves 1 as ⎋[⇧A does, and ⎋[003⇧A moves 3. Let a Move East from the last Column stay in the
       last Column, and do not wait to wrap: the next Char lands in the last Column. Never chop a
       Return. Settle a Cursor waiting to wrap in the last Column before a Backspace, ⎋[⇧A, ⎋[⇧B,
       and ⎋[⇧C, but count ⎋[⇧D from Column W+1, as macOS Terminal does: from a waiting Cursor, ⎋[⇧D
       lands in the last Column and ⎋[2⇧D in the one before it, with no chop counted. Count each
       chop in .xy_chops, a field of the Layer that starts at 0 and only grows, and count a Leap
       past the Height or the Width as item 14 and item 15 say. Start a new Layer at 0.

    9. Land a Return on Column 1 of the same Row, even with the wrap pending after a write into the
       last Column.

    10. After a Char into the last Column, with nothing after it, leave the Cursor waiting to wrap
        past x_max: an even Width has no Column W+1 for it, and an odd Width acts as W. After a
        Backspace or a Return after it, leave the Cursor inside the Writable Area.

    11. Say so when a Char cannot be written, since it lands outside the Writable Area, and leave
        the Layer half written. Let the caller drop that Layer. Never say so for a chopped Move,
        since a Move cannot leave the Screen.

    12. Do the work of items 3 to 11 in one def on the Layer, _write_some_or_all_strs_. Run that one
        def in the Shadow, and ship no second copy of the rules.

    13. Change no other Layer on any Write into a Layer. Never write through unasked.

    14. Leap to a Row on ⎋[D, ⎋[0D, ⎋[1D, ⎋[7D or ⎋[007D, the Pn being 1 or more decimal digits, in
        _write_some_or_all_strs_. Leap to Row 1 on ⎋[D, ⎋[0D and ⎋[1D. Chop a Pn past the Height to
        the last Row, as macOS Terminal does, and count the chop in .xy_chops. Count nothing for a
        Pn of 0. Keep the Column. Leave a Cursor waiting to wrap still waiting, as macOS Terminal
        does and as no A B C D Move does. Fail an assert on ⎋[1;2D and ⎋[⇧?7D, not silently.

    15. Leap to a Column on ⎋[⇧G, ⎋[0⇧G, ⎋[1⇧G, ⎋[7⇧G or ⎋[007⇧G, the Pn being 1 or more decimal
        digits, in _write_some_or_all_strs_. Leap to Column 1 on ⎋[⇧G, ⎋[0⇧G and ⎋[1⇧G. Chop a Pn
        past the Width to the last Column, the real Width W+1 of an odd Width, as macOS Terminal
        does, and count the chop in .xy_chops. Count nothing for a Pn of 0. Keep the Row. End the
        wait of a Cursor waiting to wrap, as macOS Terminal does. Fail an assert on ⎋[1;2⇧G and
        ⎋[⇧?7⇧G, not silently.

    16. Insert a Row at the Cursor on ⎋[⇧L, the 3 Chars "\e[L", in _write_some_or_all_strs_ and in
        this order. Drop the Writes of the last Row. Move down one Row each Write of each Row at or
        below the Cursor, and leave each Write above the Cursor where it is. Write the Cursor Row
        full of plain Spaces, from Column 1 to the real Width W+1 of an odd Width, and plain even
        while ⎋[7M is in force, as macOS Terminal paints it: Reverse is no Background Colour. Leave
        the Cursor where it is, and leave it waiting to wrap while it waits, as macOS Terminal does
        and as no Move does. Do the work in the same dict of Writes, never a copy. Take a Pn of
        decimal digits, as ⎋[3⇧L inserts 3 Rows, and a Pn of 0 as 1. Insert no more Rows than lie
        from the Cursor down, as macOS Terminal does, and count no chop in .xy_chops. Fail an assert
        on ⎋[1;2⇧L and ⎋[⇧?7⇧L, not silently.

    17. Delete the Row at the Cursor on ⎋[⇧M, the 3 Chars "\e[M", in _write_some_or_all_strs_ and in
        this order. Drop the Writes of the Cursor Row. Move up one Row each Write of each Row below
        the Cursor, and leave each Write above the Cursor Row where it is. Write the last Row full
        of plain Spaces, from Column 1 to the real Width W+1 of an odd Width, and plain even while
        ⎋[7M is in force, as macOS Terminal paints it. Leave the Cursor where it is, and leave it
        waiting to wrap while it waits, as macOS Terminal does. Do the work in the same dict of
        Writes, never a copy. Take a Pn of decimal digits, as ⎋[3⇧M deletes 3 Rows, and a Pn of 0 as
        1. Delete no more Rows than lie from the Cursor down, as macOS Terminal does, and count no
        chop in .xy_chops. Fail an assert on ⎋[1;2⇧M and ⎋[⇧?7⇧M, not silently.

    18. Leap to a Row and a Column on ⎋[⇧H, ⎋[;⇧H, ⎋[5⇧H, ⎋[5;⇧H, ⎋[;7⇧H, ⎋[5;7⇧H or
        ⎋[005;007⇧H, in _write_some_or_all_strs_. Take zero, one or two Pn, each empty or 1 or more
        decimal digits, the Row first and then the Column. Take an empty or missing Pn as 1, and a
        Pn of 0 as 1, so ⎋[⇧H and ⎋[0;0⇧H leap to Row 1 Column 1. Leap to the Row as item 14 says
        and to the Column as item 15 says, so ⎋[5;7⇧H leaps to Row 5 Column 7. Chop a Pn past the
        Height to the last Row, and a Pn past the Width to the last Column, the real Width W+1 of
        an odd Width, as macOS Terminal does, and count each chop in .xy_chops: 0, 1 or 2 for one
        ⎋[⇧H. Count nothing for a Pn of 0. End the wait of a Cursor waiting to wrap, as macOS
        Terminal does. Fail an assert on ⎋[3;7;9⇧H and ⎋[⇧?7⇧H, not silently.

    19. Spell a Str that redraws the Layer on a blank Screen of the same Size, in form_dump_text,
        given the Row and the Column to leap to first. Fail an assert on a Row or a Column off the
        Screen or past the last Column, and on a Cursor of the Layer that waits to wrap. Start with
        exactly one ⎋[⇧H naming that Row and that Column, and work by relative Moves from there:
        spell no second ⎋[⇧H, no Return, and no Newline. Write each Write inside the Writable Area,
        by Row and then by Column, each run of neighbouring Columns of a Row as one run of Chars.
        Skip each Write outside the Writable Area, such as the Space of a Row filled by ⎋[⇧L in
        Column W+1 of an odd Width. Skip each plain Space at the East end of a Row too, East of the
        last Write of the Row that is more than a plain Space, since the Terminal fills such Spaces
        in after ⎋[⇧L and ⎋[⇧M, and keep each plain Space West of that Write. Spell each Move with a
        Pn of 1 or more, never a Move of nothing, and spell the Column Move before the Row Move,
        since only ⎋[⇧D counts from a Cursor waiting to wrap. Spell ⎋[M and the Text Styles of a
        Write only when they differ from the Text Styles in force. End by moving to the Cursor of
        the Layer and restoring the Text Styles of the Layer, so the Cells the Str redraws never
        depend on the Row and the Column given to leap to first. Prove each piece in an empty Fork
        Layer on every call, and fail an assert unless the Fork counted 0 chops, and ended at the
        Place and in the Text Styles of the Layer, holding the Writes of the Layer that it did not
        skip. Change nothing in the Layer.

    20. Insert Chars at the Cursor on ⎋[⇧@, the 3 Chars "\e[@", in _write_some_or_all_strs_ and in
        this order. Act at the Cursor Column, or at the last Column for a Cursor waiting to wrap in
        Column W+1, and leave the Cursor where it is, still waiting to wrap while it waits, as macOS
        Terminal does and as no Move does. Take a Pn of decimal digits, as ⎋[3⇧@ inserts 3 Chars,
        and a Pn of 0 as 1. Move East by the Pn each Write of the Cursor Row at or East of the
        acting Column. Drop each Write pushed past the last Column, the real Width W+1 of an odd
        Width. Write the Pn Columns from the acting Column full of plain Spaces, plain even while
        ⎋[7M is in force, as macOS Terminal paints them. Leave every other Row alone. Do the work in
        the same dict of Writes, never a copy. Fail an assert on a Pn of more than the Columns from
        the acting Column to the end of the Row, since macOS Terminal does not stop there: it spills
        the extra blanks onto the Rows below, and ⎋[32100⇧@ wipes the whole Screen. Fail that assert
        before the Shadow writes any Byte, since the Shadow tries each Write in a fork Layer first.
        Count no chop in .xy_chops. Fail an assert on ⎋[1;2⇧@ and ⎋[⇧?7⇧@, not silently.

    21. Delete Chars at the Cursor on ⎋[⇧P, the 3 Chars "\e[P", in _write_some_or_all_strs_ and in
        this order. Act at the Cursor Column, or at the last Column for a Cursor waiting to wrap in
        Column W+1, and leave the Cursor where it is, still waiting to wrap while it waits, as macOS
        Terminal does. Take a Pn of decimal digits, as ⎋[3⇧P deletes 3 Chars, and a Pn of 0 as 1.
        Delete no more Chars than lie from the acting Column to the end of the Row, the real Width
        W+1 of an odd Width, as macOS Terminal does for ⎋[32100⇧P, and count no chop in .xy_chops.
        Drop the Writes of the Cursor Row in the deleted Columns. Move West by the count each Write
        of the Cursor Row East of them. Write the last count Columns of the Row full of plain
        Spaces, plain even while ⎋[7M is in force, as macOS Terminal paints them. Leave every other
        Row alone. Do the work in the same dict of Writes, never a copy. Fail an assert on ⎋[1;2⇧P
        and ⎋[⇧?7⇧P, not silently.
```

```
Spec of TerminalShadow.

We meet spec as tested by _try_shadow_layer_, _try_shadow_writes_, _try_shadow_top_layer_,
_try_shadow_duck_, _try_shadow_insert_row_, _try_shadow_delete_row_, _try_shadow_insert_chars_,
_try_shadow_delete_chars_, _try_shadow_forget_hold_, and _try_shadow_drop_:

    1. Hold a Terminal, a Base Layer named .base, and a Top Layer named .top. Read everything
       known of the Screen from .base. Forward .base_place by property and is_writeable_base_area
       by def, each from .base, and forward nothing else of a Layer, but for the two writes that
       items 16 and 17 say.

    2. Keep no Write before any write, and none after only the Terminal's Replies.

    3. Fail an assert before any Byte goes out, on any write made before the Terminal replies, even
       one of no Char.

    4. In str_write_base_tb, take each Write through a new Layer made from .base as a Fork.
       Assert the Write can be made, then take the same Write into .base itself, and only then
       write the Bytes to the Terminal. Fail an assert before any Byte goes out on a Write that
       cannot be made, and leave the Shadow as it was.

    5. In is_writable_place_after_strs, take the Write through a new Layer, made from the Top Layer
       while that is on, else from .base, drop that Layer, and say yes only when the Write moves in
       full, with no chop counted, and the Cursor ends inside the Writable Area. Say no to a Move or
       a Leap that an edge cuts short, and yes to the same one a step from the edge. Say no to a
       Char into the last Column with nothing after it, and yes to a Backspace or a Return after it.

    6. Call .top off when its Place is 1 by 1, as at the start, and on once str_write_top_tb has
       written through it. In str_write_top_tb, take each Write through a new Layer made from .top
       while .top is on, else from .base, as a Fork. Assert the Write can be made. Turn .top on
       at the Place and Text Styles of .base while it is off, then take the same Write into .top
       itself. Leave .base as it was, its Place and its Text Styles too.

    7. In undo_top_tb, write nothing while .top is off. Else walk the Terminal Cursor from where
       .top has it over each Cell of .top, row by row, assert that .base wrote that Cell, and write
       the Base Layer's Char there, and guess nothing. Write the Text Styles of a Cell ahead of its
       Char only when they differ from the Text Styles in force, apart from each ⎋[m. Then put the
       Terminal Cursor and the Text Styles where .base has them, even when .top holds no Cell, again
       writing the Text Styles only when they differ from the Text Styles in force, and turn .top
       off by clear_layer.

    8. In clear_layer, forget the Layer's Writes and Text Styles, set .xy_chops back to 0, and
       shrink its Place to 1 by 1.

    9. Say a Layer is_writeable_area only when every Cell of the Area, from the Cursor east for the
       width and south for the height that the caller gives, is a Cell where a Char may be written.

    10. Say a Layer is_shadowed_area only when the Layer has written every Cell of the Area, from
        the Cursor east for the width and south for the height that the caller gives.

    11. In shadow_read_data_else, take a Cursor Reply into .top while .top is on, else into .base.
        Take a Screen size Reply into .base, and into .top too while .top is on. Never turn an
        off .top on by a Reply.

    12. In undo_top_tb, move to each Cell by relative Moves, East or West and then South or North,
        never by a Return. Count a Move West from Column W+1 while the Cursor waits to wrap, as
        ⎋[⇧D counts it, so the Move lands on the Column asked for. Spell nothing for a step of 0.
        Let the Shadow cope with a Pn after ⎋[ and before A B C D, and take a Pn of 0 as 1.

    13. Refuse ⎋[⇧L, ⎋[⇧M, ⎋[⇧@ and ⎋[⇧P, with or without a Pn of decimal digits, through the Top
        Layer, since the Top Layer as yet cannot undo a Row Insert, a Row Delete, a Char Insert or a
        Char Delete. In str_write_top_tb, fail an assert before any Byte goes out on a Str holding
        ⎋[⇧L, ⎋[3⇧L, ⎋[⇧M, ⎋[3⇧M, ⎋[⇧@, ⎋[3⇧@, ⎋[⇧P or ⎋[3⇧P. In str_write_base_tb, fail an assert
        before any Byte goes out on such a Str while .top is on, and take every other Write as
        before.

    14. In str_drop_unwritable_chars, take the Write through a new Layer made from .base, one Write
        at a time, as _write_some_or_all_strs_ cuts a Str into Writes. Keep each Control and each
        Char the Layer can write, in order, and drop each Char it cannot write, such as a Char at a
        Place outside the Writable Area, and count each drop. Give back the kept Writes joined and
        the count of drops: an empty Str gives an empty Str and 0, and a Str that all fits comes
        back whole with 0. Count a Move or a Leap that an edge chops as no drop, and keep it, so the
        kept Str may still chop. Leave the Cursor of the Layer where it was for a dropped Char, so a
        Move after it lands as the Layer finds it. Write no Byte, and change neither Layer, .base
        and its Place and its .xy_chops too. Leave is_writable_place_after_strs as item 5 says.

    15. In str_place_after_strs_else, take the Write through a new Layer made from .base, and give
        back a clone of the Place of that Layer: after Moves, Leaps, and Bells, and after a Move or
        a Leap that an edge chops, so a chop is judged by where the Cursor lands. Give None when
        the Layer cannot write all the Str, such as for a Char at a Place outside the Writable
        Area. Write no Byte, and change neither Layer, .base and its Place and its .xy_chops too.

    16. In top_write_forget, forget the Write that .top holds at the (Column, Row) given, and no
        other Write, and write no Byte. Fail an assert when .top holds no Write there, and leave
        .base as it was.

    17. In base_space_hold, hold a Space with no Text Styles in .base at the (Column, Row) given,
        and write no Byte. Fail an assert when .base holds a Write there already, so it adds and
        never replaces, and leave .top as it was.

    18. Duck each Pixel Skid, the 1 Pixel line that a shown Cursor below Row 1 can leave in the
        picture of the Row above, in a Terminal window not in front. Start each Write to the
        Terminal with a trip, ⎋[⇧A ⎋[⇧B, the Cursor up one Row and back down, when the Cursor stands
        below Row 1. Take a Write of the Base Layer, a Write of the Top Layer, and an undo of the
        Top Layer alike, and judge the Row by where .top has the Cursor while .top is on, else by
        where .base has it. Write the trip to the Terminal only, and shadow it in no Layer, since it
        leaves the Cursor and every Cell as they were. Start no trip on Row 1. Write no Byte at all
        for a Write of nothing, nor for an undo with nothing to put back, and so no trip. Leave the
        Place, the Cells, and the Text Styles in force of each Layer as the Write alone would leave
        them. Since the trip ends the wait of a Cursor waiting to wrap, write the Cell of the last
        Column again after the trip, in its own Text Styles, and then put the Text Styles in force
        back, so the Cursor waits to wrap again and no Cell on the Screen changes. Take that Cell
        from .top when it holds it, else from .base. Start no trip when neither holds it, so the
        wait stays. Leave to the Farewell the last rest of the Cursor before quit, and leave undone
        each write that passes no Shadow, such as the four print Eggs.
```

## § 11 SqaxelsWorker

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

```
Spec of the ⇥ Tab of sqaxels.py, in form_next_circles_holds_else, form_feed_circle_by_xy_else,
form_hold_tabs_else, and form_next_hold_by_out_xys, and of the Fans, Outputs, and Inputs that
form_sqaxels_reading reads.

We meet spec as tested by _try_sqaxels_circles_, _try_sqaxels_gates_, _try_sqaxels_hold_,
_try_sqaxels_hold_digit_, _try_sqaxels_feed_marks_, _try_sqaxels_tied_fan_, and _try_sqaxels_quirks_:

    1. Hold what each Buffer and each Gate sends Out till its Inputs have decided otherwise for as
       many ⇥ in a row as the hold says, and then send the answer Out.

    2. Read the hold from the Digits and the X and x among the Chars U+0021..U+007E in the 24
       Sqaxels within 2 Sqaxels of each Output Pin, the 5 by 5 block of Sqaxels around it less
       itself, so a Digit may touch the Pin or stand one blank Sqaxel off, and a Digit 2 blank
       Sqaxels off is not read. Read no other Char, so a caption such as Gate Delay holds nothing.
       An Output Pin is a Pin that does not flow into the drawing.

    3. Take a hold of 4 when no Digit is there, and when each Digit or X or x there is X or x.

    4. Take a hold of 1..9 when each Digit or X or x there is one same Digit 1..9, so a 2 means 2
       ⇥ in a row.

    5. Ring the Bell and roll nothing at a ⇥ when the Chars read there include a 0, two different
       Digits, or a Digit with an X.

    6. Read the hold again at each ⇥, so a Digit struck over another changes the hold, and let
       the count of ⇥ carry on: send the answer Out once the count reaches the new hold.

    7. Paint a few more Edges for each ⇥ of the count, over the hold, and never the last Edge
       before the answer is sent, even for a count that stands over a hold that shrank.

    8. Feed a lo 🔵 in at each Pin that flows into the drawing when each Char U+0021..U+007E in
       the 8 Sqaxels touching it is 0, and a hi 🟠 when each is 1.

    9. Feed no Large Circle in at such a Pin when each Char there is X or x, so what flows on
       from the Pin goes undecided as the earlier Large Circles roll on and off. Ring no Bell
       when each such Pin says X, and roll the earlier Large Circles along as ever.

    10. Ring the Bell and roll nothing at a ⇥ when any such Pin has no Char there, or a Char other
        than 0, 1, X, and x, such as + or -, or a mix of 0, 1, and X.

    11. Let X at each Pin that flows into the drawing take back what a hold of 4 ⇥ sent Out: after
        4 ⇥ of nothing decided, the Output goes back to no Large Circle.

    12. Take each Fan that flows in at 2 or more sides as having no single clear Input, as when 2
        Gates send Out into one Fan, and flow nothing out of it, nor back into any of those wires.

    13. Flow each such wire from its Output toward the Fan as ever, since its Gate decides that
        direction, so it keeps its Arrows, and a Large Circle rolls along it to the last Sqaxel
        before the Fan, and rolls off the end of the wire there, never into the Fan, which a Buffer
        leaps none into either.

    14. Show each such Fan as F F with no Arrow, in the Arrows and in the Letters, even with a dead
        Sqaxel at each of its four corners, and show a wire or a Pin past it as W W or P P with no
        Arrow when no Gate says which way it flows, where no Large Circle rolls.

    15. Ring no Bell for such a Fan, and roll the rest of the drawing as ever.

    16. Flow out of each Fan that flows in at just 1 side, as ever, so the same drawing with one
        of its 2 Gates left out flows from that Gate through the Fan to both its other sides.

    17. Read each wire Sqaxel that has 3 or more Edges around it as an Output, so a wire that meets
        a Buffer or a Gate at the middle of a side always reads as an Output there, never an Input.

    18. Read a wire Sqaxel as an Input only when it has 2 or fewer Edges around it, so only a wire
        at a corner reads as an Input, and no 1 Input at the middle of a side can be drawn.

    19. Read a Char that touches a Pin that flows into the drawing, and sits within 2 Sqaxels of an
        Output Pin, both ways, as the mark of the first Pin and as the hold, so a 1 there feeds a
        hi 🟠 and holds for 1 ⇥, and a 0 there feeds a lo 🔵 and rings the Bell for the hold.

    20. Count each Pin that does not flow into the drawing as an Output Pin for the hold, a lone
        live Sqaxel with nothing around it included.
```

```
Spec of the ⇧⇥ Shift Tab of sqaxels.py, in take_strikes_tb and ts_write_letters_top_tb.

We meet spec as tested by _try_sqaxels_letters_, _try_sqaxels_directions_, _try_sqaxels_circles_,
and _try_sqaxels_views_over_:

    21. Write the Arrows at the first ⇧⇥ and the Letters at the second over what the Top Layer
        holds, and clear the Top Layer first only at the third ⇧⇥.

    22. Write each Cell of the Arrows or the Letters once, and only where the Top Layer holds
        something else.

    23. Put the Base Layer back, in the same Write, at each Cell that the Top Layer holds and the
        Arrows or the Letters leave.

    24. Hold a plain Space in the Base Layer at each Cell of a dead Core never written, and write
        that Space nowhere, since the Letters write over it.

    25. Leap the Cursor back after the Write to where it was in the Top Layer.
```

```
Spec of each Char and each Space struck in sqaxels.py, in take_strikes_tb, ts_take_chars_tb, and
ts_write_char_base_tb.

We meet spec as tested by _try_sqaxels_text_once_, _try_sqaxels_letters_, and
_try_sqaxels_circles_:

    26. Write each Cell of the Pair of a Space, or of a Char at a West Column, once, and the one
        Cell of a Char at an East Column once, under the Arrows, the Letters, and the Large
        Circles, and then clear the Arrows or the Letters.

    27. Forget what the Top Layer held at the Cells written, so that neither the Write of the
        Large Circles that follows nor the Undo writes them again.

    28. Step East over the West Cell or the East Cell of the Pair of a Char at a West Column, or
        over the Cell of a Char at an East Column, instead of writing it, when the Base Layer holds
        that Cell as the same Char in Plain and the Top Layer holds nothing there, and the next
        Pixel fits East of it.

    29. Write the Space into the East Cell of the Pair of a Char when the Base Layer never held
        that Cell, since the Terminal may show old Text there, and when the Top Layer holds it,
        since a Large Circle is 2 Columns wide.
```

```
Spec of the ⇥ Tab of sqaxels.py over the Arrows or the Letters, in ts_take_tab_tb.

We meet spec as tested by _try_sqaxels_tab_over_, _try_sqaxels_circles_, and
_try_sqaxels_cloud_shell_:

    30. Write each Large Circle and each painted Edge at a ⇥ over what the Top Layer holds, the
        Arrows or the Letters included, and never clear the Top Layer first. Write each Cell once,
        and only where the Top Layer holds something else, and put the Base Layer back, in the
        same Write, at each Cell of the Arrows or the Letters that the ⇥ leaves, as items 22 and
        23 say for a ⇧⇥.

    48. Leap to Column 1 of the Row and then ⎋[C to the Column, when the env var CLOUD_SHELL is
        set, since Google Cloud Shell counts a Large Circle as 2 Columns in ⎋[H and as 1 Cell in
        what it writes and in ⎋[C, so its ⎋[H lands 1 Cell West per Large Circle West of the
        Column. Leap by ⎋[H alone otherwise, and at Column 1.
```

```
Spec of the launch, the park, and io.typescript of sqaxels.py, in show_sqaxels, form_park_text,
form_clean_dump_text, and form_clean_row_text_if.

We meet spec as tested by _try_sqaxels_park_, _try_sqaxels_launch_, _try_sqaxels_chars_,
_try_sqaxels_clean_dump_, _try_sqaxels_clean_row_, and _try_sqaxels_grid_:

    31. At Launch, once both Replies have come, revert the Text Styles, show the Real Cursor, and
        leap to Row 1 Column 1, whatever Row and Column the Reply of the Cursor said. Write no
        Backspace, since Column 1 starts a Pixel.

    32. At Quit, save io.typescript as the Str that form_clean_dump_text spells for Row 1 Column 1,
        less its first ⎋[1;1⇧H, and then the park. Spell no Leap in io.typescript, only relative
        Moves. Build form_clean_dump_text from the Rows that form_dump_texts spells: write a plain
        Space into each Cell West of the last Write of a Row that holds none, as ⎋[⇧L fills a Row,
        and put ⎋[⇧M ⎋[⇧L after the Moves that enter each Row that holds a Write, so the Row comes
        back blank. Clean as well each Row between the first Row and the last Row that hold a Write
        and holds none itself, by Moving down one Row at a time. Clean no Row for a Shadow with no
        Write, nor any Row above the first or below the last Row that holds a Write. Dump the Shadow of a replay to
        spell the same Bytes again.

    33. Spell the park as a Return and then the Move from the Row of the Cursor to the Row 2 below
        the last Row drawn, else 1 below, else the same Row: ⎋[nB down, ⎋[nA up, and no Move at all
        for the same Row, never a count of 0. Write the same park to the Terminal at Quit.

    34. Save the same Bytes in io.typescript from the same Strikes, wherever the Cursor was at
        Launch. Replay io.typescript and quit at once, to save the same Bytes again.

    35. At Launch, replay io.typescript less the park at its end, a Return and then at most one
        ⎋[nA or ⎋[nB, so that the Cursor stays where the last Quit left it. A Return starts the
        park and no other Move does, since form_dump_text spells no Return.

    50. Put ⎋[⇧M ⎋[⇧L first in the Write of each Pixel or Char that lands in a Row where the Base
        Layer holds no Cell, so the Row comes back blank, as a Replay of io.typescript leaves it,
        and put nothing first in a Write into a Row that holds a Cell. Close the Top Layer before
        such a Write, since the Top Layer forbids editing Rows, and leave it on for any other.
```

```
Spec of the ⏎ Return of sqaxels.py, in take_strikes_tb.

We meet spec as tested by _try_sqaxels_return_, _try_sqaxels_grid_, and _try_sqaxels_pty_quit_:

    36. Quit at the triple of ⏎ ⏎ ⏎, and write no Bell for any of the three, so the Bytes written to
        the Terminal hold no Bell at all, while an é still rings one.

    37. Count each ⏎ toward the quit as ever, and do nothing else with it.
```

```
Spec of the West Column and the East Column of a Pixel in sqaxels.py, in take_strikes_tb,
form_phase_leap_if, ts_take_chars_tb, ts_write_char_base_tb, and ts_write_char_east_base_tb.

We meet spec as tested by _try_sqaxels_phase_text_, _try_sqaxels_phase_, _try_sqaxels_grid_,
_try_sqaxels_phase_quit_, _try_sqaxels_owner_drawing_, _try_sqaxels_east_char_ignored_, and
_try_sqaxels_text_once_:

    38. Write a Char struck at a West Column into that Column, and a Plain Space into the East
        Column, and leave the Cursor on that East Column, so that the Pair stays whole and no half
        of a Reverse Pair is left beside a Char.

    39. Write just a Char struck at an East Column there, Plain, and step East onto the West
        Column of the next Pixel when a whole Pair fits there, else stay on that East Column,
        never waiting to wrap, so that a further Char writes over that Cell. So a pasted Twin
        from Column 1 shows Twin in Columns 1 to 4 and leaves the Cursor on Column 5.

    46. Take the ⌥␢, which sends U+00A0 No-Break Space, as the Char U+0020 Space, since a Space
        struck alone toggles. Write that Space as items 38 and 39 write any Char, and so toggle no
        Pixel, leap nothing before it, and ring no Bell.

    40. Before acting on a taken Strike that is not only Text, leap the Cursor from
        an East Column one Column East onto the West Column of the next Pixel when a whole Pair
        fits there, else one Column West onto the West Column of its own Pixel. Do so for each
        Arrow, ⇥, ⇧⇥, each Control we forward or toss, a ⏎, and each Strike that rings the Bell,
        and leave an Open Frame not yet taken, with no Text in it, where it is.

    41. Handle each Char and each Space of a paste in the order they came, and write each Space of
        a paste as items 38 and 39 write any Char, so that a pasted Alfa Bravo shows Alfa Bravo.
        Leap before a Space struck alone, so that it toggles the Pixel it leapt onto. Take a
        Terminal's one Read of 2 or more Chars as a paste, as Terminal.app sends it, with or
        without Bracketed Paste.

    42. Write each such leap into the Top Layer while it is on, else into the Base Layer.

    43. Take the Cursor on either Column of a Pixel that fits as the Cursor between Strikes: assert
        that at the top of each Strike, at the end of the Strikes, and after the replay at launch,
        and assert the West Column wherever a Pixel is toggled, led, or read.

    44. Save a Cursor that rests on an East Column in io.typescript as relative Moves, as for any
        Column, and replay it there at launch, so that the same Bytes save again, and the
        io.typescript of a drawing made before these items replays and saves the same drawing.

    45. Read no Char in an East Column. Keep the mark of a Pixel, and the hold read from the Chars
        near a Pin, as the Char in its West Column, so that a Char in an East Column changes no
        feed, no hold, and rings no Bell.

Spec of each Intercardinal Arrow and each ↑↓ and →← of sqaxels.py, in take_strikes_tb,
is_leaping_arrow, ts_take_arrow_tb, ts_turn_drawing_tb, and form_turn_text_else.

We meet spec as tested by _try_sqaxels_turns_:

    46. Move the Cursor at each bare Intercardinal Arrow, 1 Pixel up or down and 2 Columns East or
        West, settling for the half that fits and bouncing to the opposite only when neither half
        fits. Turn the drawing a quarter turn at each Shifted Intercardinal Arrow instead:
        clockwise at ⇧↗ and ⇧↘, toward the East, and counterclockwise at ⇧↖ and ⇧↙, toward the West. Turn each Pixel as a Pair of Cells, so a Char keeps its Column and
        stays upright, and turn about the middle of the Pixels that the drawing fills, rounding
        the corner toward the North and West, then slide the turned drawing back onto the Screen
        past any edge it crossed.

    47. Flip the drawing top to bottom at ↑↓, and left to right at →←, in place, where ↑↓ and →←
        are the Strikes of two opposite Cardinal Arrows struck together, Shifted or not.

    48. Ring the Bell and change nothing of the drawing when the turned drawing is bigger than the
        Screen, such as 30 Pixels in a row turned on a Screen 24 Rows high. Turn
        nothing, and ring no Bell, for a drawing of no Pixels.

    49. Clear the Arrows or the Letters from the Top Layer before a turn or a flip, then write the
        Large Circles again, and leap the Cursor back to where it was.

Spec of the ⌃L of sqaxels.py, in take_strikes_tb, ts_take_control_tb, and ts_redraw_base_tb.

We meet spec as tested by _try_sqaxels_redraw_ and _try_sqaxels_redraw_phase_:

    50. Erase the Screen at ⌃L, and write every Cell of the Base Layer back, then leap the Cursor
        back to where it was, in the Text Styles in force. Clear the Arrows or the Letters from the
        Top Layer first. Ring no Bell, change no Pixel, and take ⌃L as no Strike toward the quit.

    51. Flip the Cursor Phase at ⌃L, after the redraw: step East onto the East Column of the same
        Pixel from a West Column, and step West onto its West Column from an East Column, so that
        two ⌃L in a row leave the Cursor where it began.
```

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people
