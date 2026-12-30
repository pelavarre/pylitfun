# Py File Repairs

On styling Python so that you judge it well, without scrolling

**Contents**

- [What a Py File Repair is](#what-a-py-file-repair-is)
- [Part 1: What the eye sees](#part-1-what-the-eye-sees)
- [Part 2: Assert early, assert often](#part-2-assert-early-assert-often)
- [Part 3: One line at a time](#part-3-one-line-at-a-time)
- [Part 4: One def at a time](#part-4-one-def-at-a-time)
- [Part 5: Classes, and the whole program](#part-5-classes-and-the-whole-program)
- [Part 6: Names](#part-6-names)
- [Grep early, grep often](#grep-early-grep-often)

<!-- Markdown Rendering injects line-breaks into paragraphs differently on Terminals of different widths.
Often we chose 68 Columns for review of this file.

123456789_123456789_123456789_123456789 123456789_123456789_12345678

We've seen 10_000 Words split across 50 Pages near here.

-->


# What a Py File Repair is

We say a Repair is a small good change to how a Py File was written.

Most of our repairs leave the results of the program unchanged,
but make the code on screen quicker to judge correctly.
Some of our repairs turn a quiet wrong answer into a loud stop.

Code can need repairs today, even while it's not producing wrong or late answers.
Code needs repairs while you hold strong reasons to fear it will turn bad tomorrow.

Each section of this short book shows one change,
and then spells out what good this small change does.
Sometimes we put the good into focus alone,
but more often we contrast the good Python we ship with the bad Python it replaces.

Some of our repairs would look odd if mixed into more conventional Python.
We can afford to make these effective repairs even when they are unconventional,
because we run a small shop, where only a few people read, edit, and judge the code.

You can weigh our every repair by its gain,
and keep only our repairs that earn their place with you.
Even when you're not in the room,
we're still chasing after our one measure that matters most:
the time to your next accurate verdict.
This book tells you how we make that time short.

This book splits into parts, and climbs up, part by part.
The simplest parts come first, the less simple next.
Inside of each part, the most obvious repair comes first, and the least obvious repair comes last.
Names come last of all, because good style in names is the hardest sell.

| Part | Scale | What you ask and we answer |
|---|---|---|
| 1 | one glyph | What did I see? |
| 2 | one assert | What is true after the line above? |
| 3 | one line | What does this line do? |
| 4 | one def | Can I judge this def without leaving it? |
| 5 | one class, one program | Where did that value come from? |
| 6 | one name | How do I say this out loud? |


# Part 1: What the eye sees


Ten repairs.


## 1.1 A word doesn't blur, when empty

**Before**

```python
names = []
ages = {}
kinfolk = ()
```

**After**

```python
names = list()
ages = dict()
kinfolk = tuple()
```

The '(', '[', and '{' marks differ by a few pixels.

A word has a more distinct shape than a single punctuation mark.
The shape of a word survives tired eyes, a small font, or a quick scroll.
When a word can replace a glyph, we write the word.

A literal that holds something, '[1, 2, 3]', stays as it is.

Please do judge this repair by how good it looks in your own world.
Some Python renderings do fade out Keywords.
Such as Microsoft's VsCode Markdown Lightmode rendering of Python, in Dec/2026.


## 1.2 A word doesn't blur, when filled

**Before**

```python
winners = [_ for _ in results if _]
```

**After**

```python
winners = list(_ for _ in results if _)
```

The '[' mark can mean a literal, a subscript, a slice, or a comprehension to form a list.
All four meanings make a grab for your attention,
slowing your thoughts till you can choose just one meaning with confidence.
We save you this cost while we write 'list(' to say 'list('.
By memory alone, without thinking,
you can see that 'list(' means 'list(', and not all of what '[' can say.

We also write 'dict(', 'set(', and 'tuple(' in this same way.
We could write blurrier comprehensions
that open on a bare glyph:  the '(', or the '[', or the '{'.
We could and we don't.
When a word can replace a glyph, we write the word.


## 1.3 Keys of a dict mean keys of a dict

**Before**

```python
if key in ages:
```

**After**

```python
if key in ages.keys():
```

A dict has three memberships:  keys, values, and items.
All three meanings make a grab for your attention,
slowing your thoughts till you can choose just one meaning with confidence.

A bare 'in' picks one of these three in a silence that slides on by, not much reviewed.
An explicit '.keys()' tells you that its 'ages' is dict-like,
and that we are testing keys, and not values, and not items.
It tells you without making you scroll back
to where we first said this 'ages' is dict-like.

By contrast, we do call on a bare 'in'
to search a list, a tuple, a string, or a set,
because they each define only one kind of 'in'.


## 1.4 Disorder & immutability come with high costs

**Before**

```python
vowels = {"a", "e", "i", "o", "u", "w", "y"}

if letter in vowels:
    print(sorted(vowels))
```

**After**

```python
vowels = ["a", "e", "i", "o", "u", "w", "y"]

if letter in vowels:
    print(vowels)
```

A list prints in the order we wrote it, today and tomorrow.
A set prints in an order nobody chose.
When you compare today's print against yesterday's,
a reorder is noise that hides the real changes.

Do you feel there are only five vowels in English?
You can already see whether we shipped the five or six or seven vowels.
You see before you think,
because we present the vowels in order, with our extras at the end.
Order helps with sight, order wins over disorder, inside your eyes, in just this way.

Every Python list keeps one order.
We reach for a set only to drop duplicates, to do set algebra,
or to test membership at a size that matters.
When we must work with a set, then we sort the set before we print it,
to give it order again, after Python so cleverly took the order out of the set.
Indeed, to stop you from having to think into the disorders of sets,
we'll substitute a Python dict for the set of its keys,
trusting the dict to keep its keys in the order we added them.

Likewise, we choose list over tuple when we write 'alfa([bravo, charlie])',
in place of the doubled parentheses of 'alfa((bravo, charlie))'.
There we lean into you knowing
that the costs of mutability are low for an anonymous list in Python.
The more dyslexic your eyes are,
the more you appreciate the clear distinctions of '([])' over '(())'.

We work with lists as first-class native constructs of Python on purpose.

We turn to sets and tuples only under pressure.


## 1.5 Shorter lists carry fewer surprises

**Before**

```python
if t.isascii() and t.isalpha():
```

**After**

```python
if t in tuple(string.ascii_letters):
```

The Before line asks a library to decide what it lets through.
You can't know if it's correct
till you remember perfectly correctly what the library says for every character in existence.
The After line names its 52 letters, and you can print and see its every letter in order.

A wide test hides what it lets through.
One of our defs, built on 'str.isalpha' and 'unicodedata.combining',
said yes to 934 characters while we meant just the five vowels "aeiou",
and nobody saw that at a glance.
A short list you can see shows you every item it lets through.

We say 'in tuple(' so that we don't let through an empty '' or a multi-letter 'abc'.
When code nearby shows you that 't' is one character,
then we can speak this guard more simply, as 'if t in string.ascii_letters:'.

Before we swap a wide test for a short list, we prove the two give the same answers.
Sometimes we count the answers with a comment,
such as 'if t in tuple("aeiou"):&nbsp; # five vowels'.


## 1.6 All the bits of the Byte can leap into your eye

**Before**

```python
escape = b"\x1b"
e_acute = b"\xc3\xa9"
```

**After**

```python
escape = b"\033"
e_acute = "é".encode()
```

If you don't work with hex much, you don't have to care.
But we often do work with bits and bytes, quite apart from character strings.

Lowercase hex digits blur into each other, in the eyes of people,
when we're speaking of just two or four hex digits.
The digits 0123456789 sit at full cap height,
while 'abcdef' mixes short 'ace' letters with 'bdf' tall ascenders,
creating a jagged silhouette that slows review.
Human-factors and mainframe conventions settled on uppercase 'ABCDEF', for short codes, decades ago.

Even so, we can't choose uppercase hex in Python,
because our PyPi Black formatter lowercases hex in every string escape,
as its way of chasing after the traditions of the C Programming Language,
hostile to the Shift Key of a touch typist.

So we fall back to speaking three-digit octal to talk about the bits of a byte.
Octal forces no lowercase letters on us.

We also write the clear meaning of printable characters straight into the source.
We let Python encode them for us,
when and only when the code does come out more clear that way.

Like the é Latin Small Letter E With Acute travels well as itself,
bringing its Byte Encoding to you.
Not so clear are the many technically printable characters
that are hard to see well alone by design,
such as the U+0301 Combining Acute Accent.


## 1.7 Viva F Strings since 2016 Python 3.6

**Before**

```python
stamp = str(hour).zfill(2) + ":" + str(minute).zfill(2)
```

**After**

```python
stamp = f"{hour:02}:{minute:02}"
```

The After line looks like its result.
You see two digits, a colon, and two digits, in that order.

Please do judge this repair by how good it looks in your own world.
Some Python renderings do fade out F Strings.
Such as Microsoft's VsCode Markdown Lightmode rendering of Python, in Dec/2026.


## 1.8 Code splits into Paragraphs

**Before**

```python
total = 0
count = 0
for row in rows:
    total += row.price
    count += 1
mean = total / count
print(mean)
```

**After**

```python
total = 0
count = 0

for row in rows:
    total += row.price
    count += 1

mean = total / count
print(mean)
```

A blank line separates one step from the next, as a paragraph break does for prose.
In the After code, you see three steps before you read a word.
We especially make a point of putting a blank line after first assigning the accumulators,
so the setup stands apart from the loop.

We haven't reduced paragraph splitting to an exact science.
We often copy the shape of the nearest sibling in the same file:
its blank lines, its argument order, its comment positions.

Splitting the lines of a Program into Paragraphs matters
as much as splitting the lines of a Poem into Stanzas.
It's some kind of unreasonable to ask reviewers to read code without such help.


## 1.9 Wrapping separates the halves of an 'and' or an 'or'

**Before**

```python
if x < 0 or x >= x_width and wrapping:
```

**After**

```python
if (x < 0) or ((x >= x_width) and wrapping):
```

The Before line leans on which of 'and' and 'or' binds tighter in Python.
You can't know if it's correct till you remember perfectly correctly what the Python rules are.

The After line shows the answer, so you think less and see more.
We wrap on the left, we wrap on the right, we wrap on the left and the right,
as needed to avoid slapping you into memorizing more Python operator precedence rules correctly.


## 1.10 Code alone can't yet ship half of what Comments can say

Three ways of repairing comments.


**1.10.1 We place our comments with intention.**

We place each comment where the eye already is.
We prefer a trailing comment ending the line, over one marooned on a line of its own.

```python
# Walk the rows, and keep the paid ones

for row in rows:
    if row.paid:
        kept.append(row)  # keeps the order the rows came in
```

We tweak the verb by the position of the comment.
A block comment is an order to the code below it, with an imperative verb:  "Walk the rows".
A trailing comment says what its line does, with a verb as witness:  "keeps the order".

Our terminal window is 101 columns.
It was 80 columns, but our people born this century revolted, so then we widened it.
When a trailing comment will not fit, we do drop it to the line below, at the same indent.
We don't abbreviate the names in the comment to make the comment fit,
because we feel two names for one thing hurt more than a comment dropped down a line.


**1.10.2 Many of our trailing comments show examples to think with.**

**Before**

```python
char_by_cap: dict[str, str]  # maps a key cap to a character
```

**After**

```python
char_by_cap: dict[str, str]  # '⇥': '\t'
```

The Before comment is precisely true, and the type already said it.
The After comment shows one real entry, and now you know what a Cap of ours looks like.


**1.10.3 Our comment says only what the code cannot.**

We comment the why, a surprise, a constraint, or a reference.
We write what is true now.
We speak history, we speak ambitions, and we don't speak promises.
We spell out an initialism at its first mention:  'Time-To-Live (TTL)'.
We join the two ends of an inclusive range with two dots:  '1..4', 'F1..F12', '0x80..0xFF',
as in the Ada Programming Language.


# Part 2: Assert early, assert often


Twelve repairs.

An assert is a sentence in the code that says "this is true here".
You read it and stop wondering.
Python checks it on every run, so the sentence stays true or the program stops.

We lean on asserts in every part of this book that follows.
Let's begin with the two lines that keep them running.


## 2.1 The first two lines of the file

```python
if not __debug__:
    raise NotImplementedError([__debug__])  # 'better python3 without -O than with -O'
```

This code is almost too clever.
It is compact, dense, compressed, and tricky.

**a) What '-O' does.**
Python has a switch, 'python3 -O'.
Under '-O', Python deletes every 'assert' before it runs the file.
The program still runs, and it runs on past every point where it used to stop.

**b) What '\_\_debug\_\_' is.**
It is a constant that Python sets for us.
It is 'True' in a plain run and 'False' under '-O'.
So 'if not \_\_debug\_\_:' asks one question:  did someone switch our asserts off?

**c) Why the check is not itself an assert.**
We could have written 'assert \_\_debug\_\_'.
But '-O' would delete that line together with all the others.
This is the one check in the file that cannot be an assert, so it is an 'if' and a 'raise'.

**d) Why 'NotImplementedError'.**
The name tells the truth.
We built a program that runs with its asserts.
We never built the program that runs without them.
And you never reviewed what we never built.

**e) Why '[\_\_debug\_\_]'.**
Python defaults to write the string you raise to your Terminal, raw.
If you raise a list or tuple, only then does it wake up and write the string Repr instead.
A raw Terminal write can do many bad things.
It can clear your screen or your scrollback.
It can change a truth printed on screen into a lie.
Raising the Repr instead of the string blocks our Raise from writing a raw string.
Even when writing the raw string is harmless, we just don't.
Even here, the raw string is 'False', and we write '[False]' instead.

Bundling these five tricks together delivers a good console experience:

```
$ python3 -O demo.py
Traceback (most recent call last):
  File "/Users/jqdoe/demo.py", line 2, in <module>
    raise NotImplementedError([__debug__])  # 'better python3 without -O than with -O'
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
NotImplementedError: [False]
```

Correct at a glance.


### The trailing comment, and why it is in quotes

The comment is a saying, spoken in the cadence of the Tao of Python:
"Beautiful is better than ugly."
The quotes mark the comment as an oft spoken proverb, and
not as a description of only this particular line.
The comment also does ride inside the traceback, as you see above.
So the person who meets this hard stop reads the saying on the same screen, and
knows to rerun without '-O'.

Python keeps 19 Koans of its Tao posted near you, over at:
python3 -c 'import this' |tail -n +3 |cat -n |expand


### What your glance gains

Every assert run without -O is now part of the program.
You can trust every assert as a fact about every run that ran through it,
and not feel forced to read the assert as a weak fuzzy unchecked hope for runs with -O.


## 2.2 Hope and occasion

Python gives no names to the two halves of an assert.
We call them the hope and occasion.

```python
assert hope, occasion
```

The hope is what we believe is true.
The occasion is what we need logged, on the day when the hope fails.

<!-- 5/Dec/2026
Python's own 'ast' module speaks of Test and Message, and the reference speaks of Expression1 and
Expression2.
We find Hope and Occasion clearer than Test and Message, and lots clearer than Expression1 and
Expression2.
-->


## 2.3 The occasion names every name in the hope

**Before**

```python
assert count <= limit
```

**After**

```python
assert count <= limit, (count, limit)
```

On the day the Before line fails, it prints nothing but its own text.
To reveal the two numbers, somebody has to go figure out
how to insert the After line into the code and reproduce the problem.
Ugh. Wrong answer.

We do this work in advance.
The After line prints both numbers the first time.
The names in the hope come first in the occasion, in the order the hope names them.

The occasion can be too large to print in full.
We may compress it down, showing its last few items, and its first few items, and its length.
Or just some of all that.
We never put secret text into the occasion,
we put a web address, a pathname, or a length there instead.

We do keep our every 'assert x is not None' bare, logging no particular occasion,
since 'x' can only be 'None' when that hope fails.


## 2.4 The occasion is a tuple, even a tuple of one

**Before**

```python
assert False, "a\nb\nc"
```

```
AssertionError: a
b
c
```

**After**

```python
assert False, ("a\nb\nc",)
```

```
AssertionError: ('a\nb\nc',)
```

A string raised as the occasion prints raw.
In a log, its line-breaks split one failure across many lines,
shown above as the 'b' and the 'c' broken off from the 'a'.
At a Terminal, a raw string can mislead you even more strongly,
because there it can hold the controls that a Terminal obeys.
It can clear your screen or your scrollback.
It can change a truth printed on screen into a lie.

Our every assert takes a tuple as its occasion, never a single raw string.
The tuple prints its every item as Python Repr spells it, quotes and escapes included.
Each failure stays on one log line, and no raw string reaches the log or the screen.
A lone item still goes inside a tuple, with the comma that makes it a tuple:  '(count,)'.


## 2.5 Don't duplicate the best asserts of Python

**Before**

```python
assert key in ages.keys(), (key,)
age = ages[key]
```

**After**

```python
age = ages[key]
```

The subscript already raises 'KeyError', and its error message already does show the key.
The extra Before line costs you another line to read, and does us no good.
We delete it.


## 2.6 Check before calling

Suppose we check a fact, and then a helper far below retests the same fact.
We keep both asserts all the same.
For example, before we call the helper:

```python
assert width >= 1, (width,)  # fails fast here, before 'divide' asserts the same
ratio = divide(area, width)
```

Correct at a glance is local.
When you judge this def, you see this def.
An assert buried in another def is out of sight today, and a later edit may remove it.

We haven't reduced "correct at a glance" to an exact science.
In practice the work nearly always goes better
if you do also assert a precondition in the caller,
where you can detail the violation and fix it.
At the same time, we don't duplicate the asserts of Python itself,
unless we have important detail to add to the occasion.


## 2.7 Check before failing

**Before**

```python
width = len(text)
height = area // width
assert width >= 1, (width, height)
```

**After**

```python
width = len(text)

assert width >= 1, (width,)
height = area // width

assert height >= 1, (height, width)
```

The Before code divides by the width before it checks the width.
Give it a width of zero, and Python raises 'ZeroDivisionError'
before giving the assert a chance to speak.

The After code requires the width be nonzero, before dividing by it.
Each After assert precedes the work it guards.
These '>= 1' asserts narrow an 'int' to a positive 'int', for all the work below them.

In the After code, the first occasion holds only the 'width',
because the 'height' does not exist yet.
The last occasion leads with 'height', the name from its hope,
and then adds in 'width', so that a failing hope delivers more context.

Informally, and on the fly, these asserts narrow the actual qualified datatype in play.
These asserts bring into Python much of the good of Logically Qualified Data Types (Liquid Types).


## 2.8 Say if we're adding a key or replacing a value

**Before**

```python
echo_by_decode[decode] = echo
```

**After**

```python
assert decode not in echo_by_decode.keys(), (decode, len(echo_by_decode))
echo_by_decode[decode] = echo
```

One line of Python writing into a dict means two different things at run time:
add a new key, or replace an old value stored at the key.
In the Before code, you cannot tell which we meant to say.
The After code says "add" with its shape.
It stops the run as soon as any key comes twice.

We'll tell a types.SimpleNamespace to add key else replace value.
We'll tell a collections.defaultdict to add key else grow at key.
But we almost never tell a dict to add key else replace value,
even though that's the fuzzy meaning that Python chose
as its primitive for assignment into dict at key.

Similarly, when we have reserved a value to mean "not yet assigned",
then we assert that value is still in place just before we replace it.
And we assert that the new value is not the reserved value.
We don't casually silently mutate over to a newer unreserved value from an older unreserved value.

```python
assert frame.stamp is None, (frame.stamp, frame)
assert stamp is not None
frame.stamp = stamp
```

We make plain the full cost to review, of reserving a value.


## 2.9 Show the preference in question

The '3' of three strikes is a preference of ours, not a law of nature.
We show the preference on screen, in each def that leans on it.

A coal miner's canary falls over when the air goes bad.
We say a **Diff Canary** is an assert that falls over when someone changes a number far away.

**Before**

```python
recent_strikes = strikes[-3:]
```

**After**

```python
_3_STRIKES_ = 3  # taking 3 in a row as meaning something more
```

```python
assert _3_STRIKES_ == 3
recent_strikes = strikes[-3:]
```

The first block sits in a table of constants at the top of the file.
The second block sits in each def that leans on the number.

In the def, you see the literal '3' and its name on neighboring lines.
You don't have to scroll to the top to learn what '\_3\_STRIKES\_' holds.
When someone changes the constant, every def that restates it stops, and
each pops up into the diff appropriately, to invite a fresh look.

Four habits follow.

- The canary is a bare assert:  only the hope, and no occasion.
  The hope itself contains the abstract name, the concrete value, and the test of their equality.
- Nearly every constant number gets this treatment,
  even a named constant with only a single use far below.
- Adding a new constant is cheap.
  A next fact gets its own name, its own comment, and its own canaries.
- We do not derive one constant from another.
  '\_2\_COLUMNS\_ = \_3\_COLUMNS\_ - 1' would hide the concrete number '2'.
  We keep the value concrete and assert the relationship.
  We don't hide today's correct value behind the code of an old calculation.

The same shape holds for a string constant.

```python
assert CURSOR_UP == "\033[" "A"
write = "\033[" "A"
```

We spell the canary and the line it guards alike, word for word.
When you ask "where did that 'A' come from", you find the answer on screen, one line up.


## 2.10 Do not lean on the quietest corners of Python

**Before**

```python
backspaces = n * "\b"
```

**After**

```python
assert n >= 0, (n,)
backspaces = n * "\b"
```

When 'n' is negative, the Before line does silently make an empty string.
You might instead believe that Python raises there, and misjudge the code on that belief.
The After code says what happens below zero:  the run stops.
We write code to say what happens.
We don't make you guess.

Is this an astonishing corner of Python?
Who can say?
It's little known among the people near us.
It works the same as a '[start: stop]' slice when '(stop < start)'.

We assert that we don't go there, because we feel it's astonishing.


## 2.11 Assert our world is small, don't branch as if it isn't

**Before**

```python
if color == "Red":
    rgb = 0b100
elif color == "Black":
    rgb = 0b000
else:
    assert False, (color,)
```

**After**

```python
if color == "Red":
    rgb = 0b100
else:
    assert color == "Black", (color,)
    rgb = 0b000
```

The Before code spends its 'else' on colors that never come.
The After code gives its 'else' instead to the last color that does come.

An assert states a fact we rely on,
whereas an 'if', an 'elif', or an 'else' separates cases.
We search the code and the docs for the cases, before we agree to ship the branch.
We don't add lines to review that no test visits.
We delete our dead code.

Again, we haven't reduced these choices to an exact science.
While the list of colors is long and rapidly evolving,
we can fall back into carrying the separate 'else:' 'assert False' after all.
Or move on into keeping the list of colors as the keys of a dict to say what to do with them all.


## 2.12 Add enough guards who never say No

**Before**

```python
time.sleep(0.123)
```

**After**

```python
slowly = True
...
if slowly:
    time.sleep(0.123)
```

We add no 'else:' to an if-branch that always only tests a truthy value,
because that 'else:' would be dead.

But we don't delete the if-branch.
Its effects are unchanging, but it's not dead.
It exists to explain why we do what it guards, like a Comment would.
But it gives you a stronger backlink, to the line where we make 'slowly' truthy,
and a stronger mention of the possible futures where 'slowly' does start changing.
It's more of a whole solution, already partly written.


# Part 3: One line at a time


Eleven repairs.


## 3.1 One failure per line

**Before**

```python
port = config["hosts"][name]["port"]
```

**After**

```python
hosts = config["hosts"]
host = hosts[name]
port = host["port"]
```

The 1 Before line compresses the 3 After lines,
by way of giving you no names for 2 of the 3 values fetched.
We consider these losses harmful.

The Before line gives you 6 ways to raise a TypeError or KeyError, all in one line.
Its Tracebacks do work hard to help you guess which of the 6 ways went wrong,
and they work harder since Oct/2022 Python 3.11 added the '~~^' pointers into the Traceback.
But guessing is not showing.
Guessing wastes attention even when the guess isn't wrong.
And guessing is harder when you're working only from the concluding line of the Traceback.

We give each dict & key & value its own source line,
to show which key raised a KeyError,
and to show which dict turned out to be a None instead and raised a TypeError.
We give each step a name:
a name for you to say aloud, a name for a log to show, a name for a debugger to edit or branch on.
No compression required, no guessing allowed.


## 3.2 Give the breakpoint somewhere to land

**Before**

```python
return "".join(reversed(text.strip())).upper()
```

**After**

```python
strip = text.strip()
join = "".join(reversed(strip))
upper = join.upper()

return upper
```

A debugger stops between lines, not inside one.

In the After code, you can stop and look at each value on its way.
You can say each step aloud too:  the strip, the join, the upper.
We name each result after the call that made it, so nobody has to invent a name.
We give a name to what the def returns.

We haven't reduced line splitting to an exact science.
Here we felt the 'join(reversed' was one thing formed by making two choices.
We could have given a name & declared the datatype of the iterable returned by 'reversed'.
And we didn't.

Similarly, we do explicitly name what we yield, before we yield it.
Our explicit name tells you what the yield does yield to the caller of the def.

```python
strike = InputStrike(nano, frames=frames)
yield strike
```

To give the debugger a line to breakpoint on,
we'll also write a named inner 'def' in place of a 'lambda'.


## 3.3 Name the thing before passing it on

**Before**

```python
pairs.append((key, value))
```

**After**

```python
pair = (key, value)
pairs.append(pair)
```

The Before line makes a thing to append and gives it no name.
People who think by speaking then have no word for it.
They can't say to themselves what is going on, well enough to approve it or reject it.

There is a second harm, and worse.
To the eye, '((x))' means '(x)', since a spare pair of parentheses changes nothing.
In the Before line, the inner pair changes everything:  it makes one argument out of two values.
A '((' with '))' that doesn't mean '(' with ')' lies to your eyes, and it lies forcefully.

This same repair is also
why our 'raise NotImplementedError([\_\_debug\_\_])' raises a list and not a tuple.
We don't write '((\_\_debug\_\_,))', because we feel that's less clear.
But we're forcing you to learn
that the costs of mutability are low for an anonymous list in Python,
if you don't know that already.
Choices.


## 3.4 Unpack a small tuple into names

**Before**

```python
splitext = os.path.splitext(name)
ext = splitext[1]
```

**After**

```python
splitext = os.path.splitext(name)
_, ext = splitext
```

The Before code makes you ask:  why 1, and not 0, or -1?
You can't know if it's correct till you remember perfectly correctly what the library returns.

The After code shows you two slots, and names the one we read.
It still requires you to remember what the library returns, but it helps you remember.
It sketches what the library returns for you, here as '_, ext ='.


## 3.5 First by first position, only the rest by keyword

**Before**

```python
fill = terminal.fill(shadow, 40, 12, 5, 20)
```

**After**

```python
fill = terminal.fill(shadow, x=40, y=12, rows=5, columns=20)
```

Which number is the row height?
The Before line sends you off to the def to find out.
The After line says which on screen, so you stay where you are.

The explicit keyword arguments help us in four more ways:

- When we rename a parameter, each call by keyword stops the run.
- When we shuffle parameters, each call by keyword keeps on running well,
  whereas every call by position can go silently wrong.
- A search for 'rows=' finds every call that counts out rows.
- The first argument reads as the subject of the sentence.

We wrap the line when the keywords make the line too long.

We do still name every argument, even the first argument,
when deleting any parameter name would make review more difficult,
as in:  'crop = terminal.crop(x=40, y=12, rows=5, columns=20)'.

We do still resort to a call by position when a def forces call by position,
such as 'replace = s.replace(old, new, count)' for every old Python.
Not until the Oct/2024 Python 3.13 did they let us say 'replace = s.replace(old, new, count=count)'.
And even the newest Python doesn't let you say 'replace = s.replace(old, new=new)'.

Please do judge this repair by how good it looks in your own world.
Some Python renderings do fade out Decimal Digits.
Such as Microsoft's VsCode Markdown Lightmode rendering of Python, in Dec/2026.


## 3.6 Say to look ahead or behind

**Before**

```python
if x == x_width:
```

**After**

```python
if x >= x_width:
```

Here 'x' names one column of the screen.
The Before guard takes 'x' only at exactly the column 'x_width'.
It says nothing of the column 'x_width + 1', nor of any column beyond.
You can't tell how we felt about 'x > x_width'.
You can't know if we slipped and forgot about it.

The After guard takes in the column 'x_width', and every column beyond.

We say when we mean "at or beyond" or "at or before" or "beyond" or "before"
because we know which we mean, when we write the code.
Rarely do we mean to branch at exactly one column,
and if we do then we can say so, less briefly and more clearly:

```python
if x_width < x <= (x_width + 1):
```

We leave alone a compare of two whole positions, such as 'free_xy != fitted_xy',
because it asks the one question of "is this not the same place".


## 3.7 Default, then override

**Before**

```python
if lstrip:
    cap = lstrip
else:
    if echo:
        cap = echo[-1:]
    else:
        cap = "?"
```

**After**

```python
cap = "?"
if echo:
    cap = echo[-1:]
if lstrip:
    cap = lstrip
```

The Before code makes you climb down through two levels of 'else' to find the "?".
The After code shows you the fallback first, and then each special case, with no nesting.

We assign a name twice in this one pattern only:
a default, and then an override of the same thing.
All inside one paragraph.

When there are only two cases, we write one conditional expression.

```python
cap = lstrip if lstrip else echo[-1:]
```

We don't nest one conditional expression inside another.

When an edit takes a branch out of a chain of 'if' and 'elif',
we choose the shape of the chain afresh.
Three lines can become one.


## 3.8 We show what our 'else' presumes

**Before**

```python
if tag == "YX":
    ask = ASK_FOR_YX
else:
    ask = ASK_FOR_HW
```

**After**

```python
if tag == "YX":
    ask = ASK_FOR_YX
else:
    assert tag == "HW", (tag,)
    ask = ASK_FOR_HW
```

Today there are two tags.
On the day a third tag comes, the Before code misreads it as "HW", and tells nobody.
The After code stops the run, and logs the surprise.

We show what the 'else' presumes,
so that you see what we thought,
so that you lose no time to guessing.

And we arrange our branches thoughtfully.

We put the short half of an 'if-else' first,
and the short parts of an 'if-elif-elif-else' first,
so that only the trailing 'else' comes out long,
when only one branch is long, as it is here.
This choice frees you to read the whole quickly,
and then decide to dig deep into the one long branch, or not.

Alternatively, when the tags are as few as two,
we may choose to depend on them remaining as few as two forever:

```python
alt_xo = "O" if (xo == "X") else "X"
```

When the tags are many, or rapidly evolving,
we look the tag up in a dict, in place of an overlong chain of 'elif'.
The lookup raises a KeyError against any unknown tag,
and its error message does show the unknown tag.

```python
ask = ask_by_tag[tag]
```

We haven't reduced these choices to an exact science.


## 3.9 Branches that cannot overlap stand apart

**Before**

```python
if not taken:
    held_strikes.append(strike)
elif is_arrow:
    arrows.append(strike)
```

**After**

```python
# Keep each Arrow we took

if taken and is_arrow:
    arrows.append(strike)

# Hold what we did not take

if not taken:
    held_strikes.append(strike)
```

In the Before code, the 'elif' carries a hidden "and taken" down from the branch above it.
You must read both branches to judge the second branch.

In the After code, you can judge each paragraph alone, under its own comment.

We order our branches thoughtfully.
Here we present first the happy path, and second the cleanup of a less vital corner.
We don't drive extremely hard to the fewest possible mentions of the 'taken' variable.


## 3.10 Less code isn't always more correct

**Before**

```python
title_href_when_triples = sorted(unsorted_triples, key=lambda triple: triple[2], reverse=True)
```

**After**

```python
def to_w_t_h(t_h_w: tuple[str, str, str]) -> tuple[str, str, str]:
    t, h, w = t_h_w  # ('Home', '/home', '2026-11-11')
    return (w, t, h)  # ('2026-11-11', 'Home', '/home')

title_href_when_triples = sorted(unsorted_triples, key=to_w_t_h, reverse=True)
```

The Before line is short, and it hides three things that matter.

Its 'lambda' gives a breakpoint no line to land on.
Its '[2]' makes you recall which slot holds the 'when'.
Its compressed brevity gives you no vision of something missing,
but it is quietly forwarding the order the triples came in,
as often as any two triples share a 'when'.

The After code is lots longer, on purpose, for the three good reasons of don't hide what matters.
In particular, when two triples share a 'when',
the After code sorts them by title next, as our 'return (w, t, h)' shows.
And by href next after that, as you can see.

However, this example also shows
that we haven't reduced adding clarity to an exact science.
We do generally write out a line like 'w_t_h = (w, t, h)' to name for you the tuple we're returning,
but we feel the scope is too small here to improve by adding that ink.

Please do judge this repair by how good it looks in your own world.
Some Python renderings do fade out Def lines.
Such as Microsoft's VsCode Markdown Lightmode rendering of Python, in Dec/2026.
It says 'def ( tuple str str str ) -> tuple[str, str, str]:'
in place of 'def to_w_t_h(t_h_w: tuple[str, str, str]) -> tuple[str, str, str]:'.
Not fit for purpose, really.


## 3.11 Look for the value already in hand

**Before**

```python
nanos = early_nanos + late_nanos
if nanos:
    zero_nano = min(nanos)
else:
    zero_nano = 0
```

**After**

```python
zero_nano = min(early_nanos[:1] + late_nanos[:1], default=0)
```

To call this a repair, and not a form of damage,
you have to walk in carrying appropriate context.

The items of these lists came in
as arbitrary-precision Python Int's that never silently overflow and wrap,
in the way of 'nano: int = time.perf_counter_ns()'.
We keep both of these lists in the order their items came,
so the min of each list is at the front of the list.
We could repeat our assertion from elsewhere
that we keep these lists in order, and we don't.

The Before code copies every item, and then walks every item,
to find what the two front items already tell.

The After code is one line for you to review, in place of the five Before lines.
The After '[:1]' takes the first item of a list, or takes nothing from an empty list.
The After 'default=0' says what comes of two empty lists, in the words of Python's own 'min'.

Before we walk a whole list of items,
we ask whether a first item, a last item, or a field already held can answer us instead.


# Part 4: One def at a time


Sixteen repairs.

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people


## 4.1 Lots of people read only the first line of a docstring

**Before**

```python
def write_bytes(data):
    """
    Write Bytes to the Terminal.

    Flushes the buffer of print before and after, so that the Bytes
    land in order.
    """
```

**After**

```python
def write_bytes(data):
    """Write and flush Bytes"""
```

The Before docstring fills 6 lines of your screen, and the After docstring fills 1 line.
Lots of living people read only the first line of a docstring.
We write for those people.

The After docstring does drop the why of the flush:  "so that the Bytes land in order".
We don't delete that thought.
We move it down into a comment, beside the line of code that it explains.

You pay for this repair on the day you come to the docstring to look for the why.
You then have to read on down into the def to find it.


## 4.2 A docstring says what the def changes, before what it returns

**Before**

```python
def take_query_bytes(self):
    """Return the Bytes to write, and stamp each Query as written"""
```

**After**

```python
def stamp_query_bytes(self):
    """Stamp each Query as promised to write soon, and return the Bytes to write"""
```

When you see "Return" come first, you believe the def changes nothing.
The Before docstring opens on "Return", and yet its def does stamp each Query.
You don't learn of the stamp till you read on past the comma.

We open a docstring with "Return" only when the def is pure.
When our def appends, stamps, writes, or deletes, we open with that verb,
and we say what the def returns after an "and".

The After docstring tweaks its tense too.
Our caller does the writing, later, so the stamp is a promise:  "as promised to write soon".
And we rename the def, so that its name leads with what the def does, same as its docstring.


## 4.3 Fewer parameters ask fewer questions

**Before**

```python
def fetch_page(url, host):
```

**After**

```python
def fetch_page(url):
    host = url_to_host(url)
```

Each parameter asks you a question at every call:  what goes here, and is it right?
The Before def asks you two questions, and the two answers can disagree.
You can't know if a call is correct till you check that its 'host' is the host of its 'url'.

The After def asks you one question.
It works out the 'host' from the 'url', and so the two can't disagree.
We do pay to work out the 'host' again at each call, and we feel that cost is small here.

We ask the same question of the defs we already have.
When every call passes the same value into a parameter, that parameter is a constant in disguise.
We delete it.


## 4.4 A default answers for the caller, out of sight

**Before**

```python
def fetch_page(url, retries=3):
```

```python
page = fetch_page(url)
```

**After**

```python
def fetch_page(url, retries):
```

```python
page = fetch_page(url, retries=3)
```

At the Before call, you can't see that a 3 is in play.
You can't know how often it retries till you scroll off to the def, and come back.
The After call shows you its 3.

A default lets the def answer a question that belongs to its caller.
When a caller forgets the argument, the Before def runs on, quietly, with its own guess.
The After def stops the run instead, with a TypeError that names the missing 'retries'.

We do make our every After call longer.
We feel the longer call is the more honest call.

This repair fits our small shop, where only a few people read, edit, and call the code.
We do keep a default in a def that strangers call,
and in a def that mirrors the def line of a library.
We say why in a trailing comment, each time.


## 4.5 Anything but a raw boolean to flip a path

**Before**

```python
page = fetch_page(url, retries=3, quiet=True)
```

**After**

```python
page = fetch_page(url, retries=3, excusables=(ConnectionError,))
```

Quiet about what?
The Before call doesn't say, and its 'True' can't say.
You have to go off to the def to learn which failures it swallows.
The After call names the one failure it forgives, on screen:  the ConnectionError.

We like a bool as a result.
As an argument, a bool says yes or no, and never says to what.
A tuple of zero items or of one item still tells you more than 'False' or 'True'.

We do make the After call longer, and we do ask you to learn our word 'excusables'.


## 4.6 We say 'None' when we have no def to call

**Before**

```python
def never_in_flight():
    return False
```

```python
is_query_in_flight = never_in_flight  # when we have no Query to ask about
in_flight = is_query_in_flight()
```

**After**

```python
is_query_in_flight = None  # when we have no Query to ask about
in_flight = is_query_in_flight and is_query_in_flight()
```

The Before code invents a def whose only job is to stand in for "no def".
You have to read two more lines, and trust one more name, to learn that nothing happens.

The After code says "no def" in the words of Python itself:  'None'.
Its 'and' gives you a falsey answer when we have no def,
and gives you the answer of the def when we have one.

The results do differ.
With no def to call, the Before code answers 'False', and the After code answers 'None'.
We loosen the datatype this little bit on purpose,
and then we test the answer only for its truth.

We write 'None' for an absent def only.
We still write an absent list as an empty list, 'list()', and not as 'None',
because empty is already a value of a list.


## 4.7 Check, then gather, then act

**Before**

```python
def keep_one_byte(self, data, nano):
    """Stamp the Byte, and keep it"""

    self.kept_bytes.append(data)
    assert len(data) == 1, (len(data),)
    self.kept_nanos.append(nano)
```

**After**

```python
def keep_one_byte(self, data, nano):
    """Stamp the Byte, and keep it"""

    assert len(data) == 1, (len(data),)

    kept_bytes = self.kept_bytes
    kept_nanos = self.kept_nanos

    kept_bytes.append(data)
    kept_nanos.append(nano)
```

The Before def keeps the Byte before it checks the Byte.
On the day its assert fails, we have already kept the bad Byte, and not yet kept its stamp.
Our two lists then disagree over how many Bytes we kept.

The After def reads as three paragraphs.
First it checks what came in.
Then it gathers what it needs from 'self', each field once.
Then it acts.

Once you trust the first two paragraphs, you can judge the third paragraph alone.
We compute before we cause a side effect.

The After def is four lines longer, and two of those lines are blank.
We spend those lines to show you where our checks end, and where our side effects begin.

A clock read or an environment lookup is a parameter that the def line didn't declare.
We place the code that fetches these undeclared parameters
just after the code that checks the declared parameters.


## 4.8 A field sampled at entry keeps its name

**Before**

```python
self.place = self.find_next_place(self.place)
self.draw(self.place)
```

**After**

```python
place = self.place

_place_ = self.find_next_place(place)
self.place = _place_

self.draw(_place_)
```

We make an unclear mutation clear.
We make the code longer, just to make the cost of mutation clear.
As we make the cost more clear,
we can more hope we'll remove the mutation,
and then everybody wins.

The Before code says 'self.place' three times, and speaks of two different moments.
You can't know which mention speaks of which moment, till you find the assignment.

We sample a field into a local of the same name, at the top of the def.
That local means the state at entry, all through the def.
We give another name, such as '\_place\_', to a value we sample later.
You then know which moment each mention speaks of.

We watch for one hazard:  a mutable object.
Our 'place = self.place' shares the live object,
so a loop that changes the object changes our 'place' too.
In such a def we say 'self.place' for the live one, or we clone the state at entry.

We make one exception:  a container that we fill through its local.
We write 'held_strikes = self.held_strikes', and then 'held_strikes.append(strike)'.
A container has an identity, and no state at entry to speak of.


## 4.9 No recursion, unless the def is tiny

**Before**

```python
def take_frames(data):
    frame, rest = take_one_frame(data)
    if not rest:
        return [frame]
    return [frame] + take_frames(rest)
```

**After**

```python
def take_frames(data):
    frames = list()
    rest = data

    while rest:
        assert len(frames) < len(data), (len(frames), len(data))
        frame, rest = take_one_frame(rest)

        frames.append(frame)

    return frames
```

To judge the Before def, you must hold a stack of calls in your mind.
Does it ever end?
You can't know till you leave the def, and learn how 'take_one_frame' shrinks what's left.

The After def loops in place of calling itself.
Its assert shows you the limit that the recursion was hiding:
we never take more Frames than our 'data' holds Bytes.
On the day when 'take_one_frame' stops shrinking what's left, the After def stops the run.
On that same day, the Before def digs on down till Python raises a RecursionError.

The results do differ for an empty 'data'.
The After def returns no Frames.
The Before def asks 'take_one_frame' to take a Frame out of nothing.

The After def is twice as long, on purpose.

We do let a def call itself when the whole def fits in one small glance.


## 4.10 A def goes right below its first caller

**Before**

```
def row_to_price
def load_rows
def print_report
def main
```

**After**

```
def main
def load_rows        # main calls it first
def row_to_price     # load_rows calls it first
def print_report     # main calls it next
```

The Before file makes you hold three names in mind before you meet the 'main' that calls them.
In the After file, you meet a call, you wonder, and you find the def just below.
The After file reads from the top down, like a story.

This order does look upside down to people who learned to put their 'main' last.

We haven't reduced the order of defs to an exact science.
A helper with several callers can't sit right below them all.
When its callers sit close together, we put it below the last of them.
When its callers sit in different sections of the file,
we put it below the lowest section that calls it.


## 4.11 A def that is right by itself

**Before**

```python
shift_bits = 0

for shift in shifts:
    shift_bits += bit_by_shift[shift]
```

**After**

```python
shift_bits = 0

for shift in shifts:
    shift_bits |= bit_by_shift[shift]
```

The Before code is right only while no caller sends the same Shift twice.
You must leave the def and read every caller to be sure.
Worse, you must be sure of every caller to come, and forever can't be reached.

The After code is right for any input, so you can stay where you are.

The results do differ when a Shift does come twice.
The Before code counts its bit twice, and the After code counts its bit once.

When we can't make a def immune like this, we assert our trust at the top of the def.
We put the value into the occasion, and we write a test that sends the bad input.


## 4.12 When the fact lives in another class, loop and limit

**Before**

```python
while keeper.kept_bytes:
    keeper.take_one_frame()
```

**After**

```python
kept_length = len(keeper.kept_bytes)
take_count = 0

while keeper.kept_bytes:
    assert take_count < kept_length, (take_count, kept_length)
    keeper.take_one_frame()

    take_count += 1
```

The Before loop ends only if 'take_one_frame' takes at least one Byte, every time.
That fact lives in another class.
You can't confirm it here, no matter how long you read.

So we write code for the case we call impossible.
The After loop counts its turns, and stops the run when it takes more turns than we kept Bytes.
You can check that count without leaving the def.
The After loop is correct at a glance, whatever the other class does.

We make the code lots longer, just to stop you from having to leave the def.


## 4.13 Forgive only the failure we can name

**Before**

```python
if status != 200:
    return tuple()
```

**After**

```python
if status == 404:  # not posted yet
    return tuple()

assert status == 200, (status, url)
```

The Before code meant to forgive "not posted yet".
It also forgave a refused login, a crashed server, and a moved page.
Our caller printed the same healthy line for all of them,
and the failures escaped our review for a long while.

The After code forgives one failure, by its number, and says its name in a trailing comment.
It lets every other failure stop the run, and it logs the 'status' and the 'url'.
We then write a test that sends a different failure through, and we watch it stop the run.


## 4.14 A generator doesn't drop an item in silence

**Before**

```python
for strike in strikes:
    if not strike.frames:
        continue

    yield strike
```

**After**

```python
for strike in strikes:
    yield strike  # an empty Strike too, since callers count them
```

The Before 'continue' drops each empty Strike, and nothing at the caller shows it.
A caller who counts the Strikes then counts too few, and can't see why from where they stand.
The After loop yields every item, and its trailing comment says so.

The After code is shorter, and that's not why we chose it.
When a loop of ours must swallow an item, its docstring says which.

"No caller of today is hurt" means harmless.
It doesn't mean correct.


## 4.15 Let a step diagnose itself

**Before**

```python
print(f"kept {len(kept_rows)} rows")
```

**After**

```python
print(f"kept {len(kept_rows)} of {len(rows)} rows from {pathname}")
```

The Before line prints 'kept 0 rows',
and then somebody has to go run the program again to learn why.
The After line prints 'kept 0 of 9 rows from prices.csv', and that explains itself.

We do this work in advance.
Our every filter and fetch prints how many it kept, out of how many, and from where.

<!-- 30/Dec/2026 todo: give this text a good home, or delete it

When a script exists to tell us about timing, each important step prints two stamps.
One is absolute, the time on the wall.
One is relative, the time since the step before.

-->


## 4.16 Four questions for a def that waits on input

A def that reads the Keyboard can pass every test we fake, and then meet a living person.
We ask four questions of such a def, and we test each answer against the real program.

- What is already in the pipe, typed ahead before we launched?
- What comes too fast, pasted or held down?
- What never comes?
- What comes when there is no Terminal at all?

When a timeout makes such a test too slow to run,
we copy the source, and shrink the constant in the copy.
Each Diff Canary of that constant stops the copy, and so shows us each place to change.

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people


# Part 5: Classes, and the whole program


Eleven repairs.

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people


## 5.1 Say frozen or not, each time

**Before**

```python
@dataclasses.dataclass
class Place:
    column_x: int
    row_y: int
```

**After**

```python
@dataclasses.dataclass(order=True, frozen=True)
class Place:
    column_x: int
    row_y: int
```

```python
@dataclasses.dataclass(order=True)  # , frozen=True)
class ByteKeeper:
    kept_bytes: bytearray  # drained in place, so not frozen
```

The Before class doesn't say if a 'Place' can change after we make it.
It doesn't say if one 'Place' can sort ahead of another.
You can't know till you remember perfectly correctly what the library defaults to.

Our every dataclass spells out 'order=' and 'frozen='.
A frozen object stays the same at every line that mentions it, so one glance covers them all.
When we can't freeze a class, we say so with '# , frozen=True)',
and we say why in a trailing comment on the field that changes.

We don't claim more for 'frozen=True' than Python gives us.
Python stops us from assigning a new value into a field of a frozen object.
Python doesn't stop us from draining a 'bytearray' in place, inside of a frozen object.
So we don't freeze our 'ByteKeeper', because there the word 'frozen' would lie to you.


## 5.2 A stored mutable must earn its place

**Before**

```python
self.kept_bytes.append(data)
self.kept_count += 1
```

**After**

```python
self.kept_bytes.append(data)
```

```python
kept_count = len(self.kept_bytes)
```

The Before code keeps a count beside the Bytes.
Our every edit to come must keep the two in step.
And you must ask, at every line:  is the count up to date here?

The After code measures the count from the Bytes, at the moment we need it.
We do pay to measure again each time, and we feel that cost is small for a 'len'.

We store a value that changes only when it is the data itself,
or a mark of how far someone has read.


## 5.3 Wrap, rather than inherit

**Before**

```python
class ScreenProxy(Screen):

    def write(self, text):
        self.writes.append(text)
        super().write(text)
```

**After**

```python
class ScreenProxy:

    def __init__(self, screen):
        self.screen = screen
        self.writes = list()

    def write(self, text):
        self.writes.append(text)
        self.screen.write(text)
```

To judge the Before class, you must read all of 'Screen'.
Which defs did we override, which do we still share, and what do those call?
You can't know till you scroll off to another class, and maybe off to another file.

The After class holds a 'Screen', and calls only its public defs.
You see all that it does, without leaving it.

The After class is longer, and it gives up a convenience.
The Before class answers to every def of 'Screen'.
The After class answers only to 'write', till we write out each next def that we forward.

We do still inherit when our subclass keeps the contract of every public def.


## 5.4 An object means what its class says

**Before**

```python
frame.head = first_frame  # holds a whole Frame here, not a header
```

**After**

```python
frames = (first_frame, second_frame)
strike = InputStrike(nano, frames=frames)
```

We had a class that holds one Frame, and we needed to hold two.
The Before line stuffs the extra Frame into a spare field, and then explains itself in a comment.
We feel that comment is the tell that the datatype is wrong.
In every other def, you trust the class to mean what it says.

The After code gives the holder an honest shape:  a tuple of whole Frames.


## 5.5 Build one object, and route everyone through it

**Before**

```python
sys.stdout = StdoutTee(sys.stdout)
```

**After**

```python
keeper = ByteKeeper(bytearray())
```

```python
keeper.str_print(text)
```

The Before line works, and its tests pass.
But at any 'print' in the file, you can no longer tell where the text goes.
You can't know till you find the one line, far away, that swapped out a global.

In the After code, each call names the object it writes through.

We pay for this repair by editing every line that prints.


## 5.6 A call admits a cost that an attribute hides

**Before**

```python
width = screen.width  # asks the Terminal, and waits for its reply
```

**After**

```python
width = screen.fetch_width()
```

The Before line looks cheap, and it isn't.
It looks like a fetch of a stored number,
while it does ask the Terminal a question, and wait for the reply.
The Before code can't say so, and so the Before comment has to say so.

A bare attribute promises you a cheap answer.
A call admits a cost.
We spend the '()' where we spend real time, and we don't hide a fetch behind an attribute.

<!-- 30/Dec/2026 todo: give this text a good home, or delete it

Likewise, 'self.' claims that a call depends on the instance.
We call a static method as 'Class.method(...)', and not as 'self.method(...)'.

-->


## 5.7 A cache keys on spelling

**Before**

```python
@functools.lru_cache(maxsize=None)
def area(width, height):
    return width * height
```

```python
area(2, 3)
area(2, height=3)
```

**After**

```python
def area(width, height):
    return _area_(width, height=height)


@functools.lru_cache(maxsize=None)
def _area_(width, height):
    return width * height
```

The 2 Before calls mean the same thing, and the cache keeps 2 entries for them.
The cache works out the same area twice.
A cache keys on how we spell the call, and not on what the call means.

The After code gives the cached def exactly 1 spelling.
Its thin wrapper in front, with no cache, takes the loose spellings, and passes on the 1 spelling.

The After code is longer by a whole def, and it gives you one more name to learn.
We pay that much only for a def we do cache.


## 5.8 No hidden knobs

**Before**

```python
pretending = bool(os.environ.get("PRETENDING"))
```

**After**

```python
PRETENDING = False  # True
```

A switch in the environment is a secret user interface.
Nothing in the Before file shows you which way someone set it.
You can't know which path ran till you ask the person who ran it.

The After line shows you the choice we made, and its trailing comment shows you the other choice.
We flip the After line by an edit, and the history of the file records each flip.

We do have to edit the file to flip the switch.
We feel that's the point.


## 5.9 Fail fast when we load, not softly as we go

**Before**

```python
port = config.get("hosts", dict()).get(name, dict()).get("port", 80)
```

**After**

```python
hosts = config["hosts"]
host = hosts[name]
port = host["port"]
```

The Before line reads a missing key as a quiet empty.
It blurs "absent" into "present and empty".
And so a typo in the config becomes port 80, and tells nobody.

The After code stops the run at the first missing key, and its KeyError does show the key.
We check the shape of a config once, as we load it, and then we work with plain subscripts.


## 5.10 A new dependency climbs a ladder

**Before**

```python
import requests
```

**After**

```python
import urllib.request
```

The Before line asks you to install a package, and to trust it.
The After line asks nothing new of you.

We climb a ladder of six rungs, cheapest first:

1. a standard library call the file already makes
2. a standard library call it does not make yet
3. one newer than the oldest Python we run on
4. a package already installed where the code runs
5. a new package to install
6. a new package to distribute

We climb a rung only for a reason the rung below couldn't give, and we say the reason.
Every import is one more place you may have to go.

We haven't reduced this climb to an exact science.
We often do write more lines to call the lower rung than we would to call the higher rung.
We feel those lines cost you less than the trip off to another package.


## 5.11 Small matters of the whole program

Five small repairs.

- We order columns and fields by what you judge a row by, with the noise last.
- We prefer the oldest spelling that works on every Python we run on.
- We write no '# type: ignore'.
  We reshape a line that the type checker rejects.
- We ship a 'breakpoint()' on purpose, as an invitation:  halt, and let a person look.
- We write a '.json' file of ours with one fixed set of 'json.dumps' options.
  Each change then shows as a small diff.

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people


# Part 6: Names


Twelve repairs.

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

This part is the hardest sell, and we know it.
Our names run long.
Some carry underscores in odd places.
A few look like a verb where you expect a noun.

Here is our case in one line.
A name is the only part of the code that you say aloud.
Our every repair below serves three acts:
to say the name, to search for the name, and to tell the name from its neighbors.


## 6.1 An aspect is a search

We often speak of an aspect of a file.
We mean the slice of lines that one search shows.

```
grep -nE 'class |def ' file.py
```

That search shows you the outline:  every class and def, in file order.

```
grep -nE '[(][(].*[)][)]' file.py
```

That search shows you each thing we made and passed on without giving it a name.

When you work this way, you find only what a search can find.
So we ask one thing of each name, all through this part:  does it search well?


## 6.2 A lone short word is a collision waiting to happen

**Before**

```python
held = bytearray()
```

**After**

```python
held_input = bytearray()
```

A search for 'held' lands in prose, in comments, and inside other names.
A search for 'held_input' lands on one thing.

The second word does us two more favors.
A typo in a two-word name is almost never another real name,
so Python or the type checker catches it.
A longer name keeps its shape under a blur, as 'tag' does beside 't'.

The pressure to shorten is real.
We feel it every time a line runs long, and we don't give in to it to make a line fit.
We do let a local that lives in a few neighboring lines keep a short name.


## 6.3 Name a result after the call that made it

**Before**

```python
stripped = name.strip("_")
mark = peek.encode()
```

**After**

```python
strip = name.strip("_")
encode = peek.encode()
```

Yes, that is a verb where you expect a noun.
Here is what it buys you.
When you see 'encode' twenty lines down, you know where it came from, without scrolling up.
And nobody had to invent a word, so nobody has to learn one.

We do lose something.
The Before 'mark' told you what the value is for, and the After 'encode' doesn't.
We trade away the what-for, to gain the where-from.

<!-- 30/Dec/2026 todo: give this text a good home, or delete it

We name a derived value as its source plus the smallest qualifier, as in 'query_names_set'.

-->


## 6.4 One name, one meaning

**Before**

```python
note = "saved " + pathname
print(note)

note = "took " + str(elapsed) + " ms"
print(note)
```

**After**

```python
saved_note = "saved " + pathname
print(saved_note)

took_note = "took " + str(elapsed) + " ms"
print(took_note)
```

When a name holds one thing for the whole def, you can enter the def at any line.
In the Before code, you can't know which 'note' you have,
till you find the nearest assignment above.

We hold the name of a def to the same rule, across the whole file.
You search for a def name, and you expect one behavior.
Two classes that each give 'take_strikes' a different job make that search lie to you.

We keep two kinds of work apart in one file with a suffix.
Our defs that speak of a place on screen end in '_place' or '_area',
as in 'is_writable_place' and 'has_much_area'.


## 6.5 The wrap: when the good name is already spent

**Before**

```python
encode = head.encode()
encode2 = tail.encode()
```

**After**

```python
encode = head.encode()
_encode_ = tail.encode()
```

Sometimes a second value has the same shape as the first, and we already spent the plain name.
When a fresh word exists, we write it.
When none comes to mind, we wrap the plain name in underscores, and move on.

Read the wrap as a name under stress.
It says:  "a second 'encode', and I had no better word".
It doesn't mark a datatype, and it doesn't mean private.
The Before '2' says less, and blurs into a count.

You may well balk at the wrap, and that's fine.
We punt the problem of the name, and we don't drop it.
Later, a better word often turns up, and then we sweep the wrap away.
The words that most often rescue us say what differs:  'next_', 'now_', 'early_', 'late_', 'alt_'.

We write the wrap symmetric on purpose.
A lone trailing underscore, 'encode_', is easy to misread.
The more dyslexic your eyes are, the easier it is to misread.
We do bless one name that ends that way, a name that rhymes with its value:
'vw\_ = f"{major}\_{minor}\_"'.

The wrap doesn't travel.
It lives in the one scope that holds the collision.
A caller that receives the value names it afresh, for what it holds there.


## 6.6 '_' for the one item of a comprehension

**Before**

```python
firsts = list(c for (_, c) in enumerate(cells) if (_ == 0))
```

**After**

```python
firsts = list(cell for (i, cell) in enumerate(cells) if (i == 0))
```

In a tuple slot, '\_' means "thrown away".
The Before line reads it afterward, so the code says one thing and does another.
The After line gives a real name to each slot it reads.

We do write '\_' for the lone item of a comprehension, where it reads as "each one".

```python
matches = list(_ for _ in strikes if (_.tag == tag))
```

There it keeps a short name such as 't' away from a neighbor such as 'tag'.
We never let '\_' reach past its own line.


## 6.7 Plurals, and the type that pays in its name

**Before**

```python
name_list = list()
seen = set()
```

**After**

```python
names = list()
seen_set = set()
```

A list is the familiar container, so the plain plural says it.
A set is the rare container, so we make it pay with a suffix.
You then don't scroll up to where we first assigned it, to learn that it's a set.
The suffix is a small tax that nudges us back toward a list.

We name a tuple of a known size by its size:  'pair', 'triple', 'title_href_pairs'.
We spell 'length', not 'len', in a name.
Our 'open_length' reads as a number, and 'open_len' reads as a def about to run.

We keep the name 'lines' for a list of strings, the rows of a text.
We give a list of anything else a noun of its own, such as 'records'.


## 6.8 Object first, verb last

**Before**

```python
def append_names_by_key(names_by_key, key, name):
```

**After**

```python
def names_by_key_append(names_by_key, key, name):
```

The After name sorts beside the value it works on.
A search for 'names_by_key' finds the dict and every helper for it, together.

The After name does read backwards, as English.
We feel the search is worth more to you than the English.


## 6.9 '_if' and '_else'

**Before**

```python
def key_caps(data) -> str:
    """Say which Key Caps sent these Bytes, if we know them"""
```

```python
def find_frame(data) -> Frame | None:
    """Find the first whole Frame, else None"""
```

**After**

```python
def key_caps_if(data) -> str:
    """Say which Key Caps sent these Bytes, if we know them"""
```

```python
def find_frame_else(data) -> Frame | None:
    """Find the first whole Frame, else None"""
```

The Before names promise a result.
Their warning waits in the docstring, out of sight of the call.

An After name that ends in '_if' warns you that the result can be empty.
An After name that ends in '_else' warns you that the result can be 'None'.
You read the warning at the call,
and you judge the 'if' or the 'else' we wrote there, without a visit to the def.

We haven't reduced '_if' to an exact science.
We'll also end a name in '_if' to mark a def that keeps its promise only under some conditions.


## 6.10 Name the parts by their role, in tuple order

**Before**

```python
name_list.append((a, b))
```

**After**

```python
title_href_pair = (title, href)
title_href_pairs.append(title_href_pair)
```

The Before line tells you that it appends two things, and doesn't tell you what they are.
The After name of the pair lists its fields, in the order the tuple holds them.
When you meet 'title_href_pairs' far below, you can unpack one without looking back.

Our names do run long this way.


## 6.11 A flag names every fact it tests

**Before**

```python
is_arrow = taken and (caps in arrow_caps)
```

**After**

```python
is_taken_arrow = taken and (caps in arrow_caps)
```

The Before name says "arrow", and hides that we test "taken" too.
The After name says both.
When an 'if not taken:' stands nearby, you see at a glance that the two can't overlap.

We haven't reduced the naming of flags to an exact science.
We don't pile up facts by rule.
We keep a fact that still tells this name from its neighbors.
We drop a fact that no longer does.


## 6.12 Draft a new name, then choose it

A name that follows a pattern already in the file needs no debate.
A name that follows no pattern is a new word in the language of the file.

So we draft the new thing under a placeholder, '\_xx\_'.
We make it run.
Then we set two or three candidate names side by side, and pick one aloud.

A name we choose after the thing works is a name for what the thing turned out to be.

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people


# Grep early, grep often


Six searches, and one question.

⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

Before we hand you a Py File, we read it as you will.
Each search below shows us one aspect to check by eye.

```
grep -nE 'class |def ' file.py              # the outline, in story order
grep -nE '[(][(].*[)][)]' file.py           # a thing passed on without a name
grep -nE '\[[^]]* for [^]]* in ' file.py    # a list built behind a glyph
grep -nE '[a-z_]\[-?[0-9]\]' file.py        # a tuple slot read by number
grep -nE '\b(\w*_)?[xy] [=!]= ' file.py     # one column or row, and none beyond
grep -nE 'assert [^,]*$' file.py            # no occasion:  a canary, or a gap
```

A search doesn't judge the code.
A search shows us where to look, and then we judge.
Each of these searches does find some lines that we then choose to keep.

And we ask one question of every def.

Can you judge it right, on one screen, without leaving it?

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people


<!-- todo: give more text a good home, or delete it as well said already


### Future Work


The Ai Bots can learn to feel what we show here?
Quantify it?
Improve it?

Say when to write more like this, and when to write less like this?


### Thanks

It's hard for me to speak while no one evidently listens.

People who have listened well as we grew this book include:

+ Geoffrey Litt
+ Gwen Chen Shapira
+ Leslie Liu
+ Rahul Manelkar

I didn't ask them for permission to celebrate their kind tweets.


### Academic cross-references

Nearby code design schools include:

+ Avoid hasty abstractions
+ Do not repeat yourself (DRY)
+ Go To Statement Considered Harmful (Dijkstra 1968)
+ Single choice principle (SCP)
+ Static single assignment (SSA)
+ You ain't going to need it (YAGNI)

We make the code more correct at a glance when we make it more concrete.
We're writing more concrete code in place of slightly more abstract code
that's lots more difficult to review correctly.
As often as we do choose to expand more detail inline,
we make the detail more visible to review on screen and in diffs.


### We wrote this for you

You have a Py File open, and someone asks you:  is it right?

This book is about that moment.
You are the judge, and we are the people who shipped the file.
Our job is to make your verdict quick, sure, and correct.

A quick glance has a size.
It is one screen, read once, with no scrolling and no jumping to another file.
As soon as you look away from the lines in front of you, the glance is over.

We respect how small your glance is.
We try to never give you the feeling that you must flip back and forth to make sense of a screen.

All the same, our work can serve you better
when you do put up a portrait screen in place of a landscape screen.
For example, you can glance over 70 lines of code at a time, in place of 35.
Bigger displays and younger eyes can take more lines into a glance.
2X taller does mean 2X more lines, however many lines that is for you.


### Why you give us work for hire

We succeed at listening.
We hear you so very well that we come out delivering early, under budget, and beyond spec.
We take a series of quick sure correct verdicts from you.
Together, you & we walk on out:  quick quick to get to where you're going.

Even when you're not in the room,
we're still chasing after our one measure that matters most:
the time to your next accurate verdict.
This book tells you how we make that time short.

To raise your accuracy, to save you time, we will accept difficulties.
We may spend more time writing the code,
we may add more lines of code,
we may even resort to writing clever code.
Whatever it takes to keep your verdict quick, sure, and correct.


### When Engineering is the art of processing on insufficient information

We notice three tradeoffs come up time and again, in such work:

1. We bend the spec a little,
when a small bend buys a quicker, surer, or more correct review.

2. We count churn in tests as free, when we weigh two designs.
We change enough to look as if we knew where we were going before we started.
This choice makes our work easier to read.
Better still if you read this book early, so you have less to rework.

3. We choose the concrete over the abstract.
For example, we'll say when we're counting "aeiouwy" as vowels,
rather than writing out the complete correct Unicode formula
to pick those seven Letters out of the English Alphabet.
The more abstract form could be correct, and might not be correct,
so then we don't demand that you make the time up front now to judge it well.

-->


<!-- explain 'parts = urllib.parse.urlsplit(address)' -->


<!--

# posted as:  https://github.com/pelavarre/pylitfun/blob/main/docs/py-file-repairs.md
# copied from:  git clone https://github.com/pelavarre/pylitfun.git

-->
