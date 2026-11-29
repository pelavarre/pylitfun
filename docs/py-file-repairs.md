⚠️ ↓↓↓ Below written by Claude·Ai, reviewed by almost no living people

# Py File Repairs

*On styling the Python so you judge it well without scrolling*

### Contents

- [Before we start](#before-we-start)
- [Part 1: What the eye sees](#part-1-what-the-eye-sees)
- [Part 2: Asserts, early and often](#part-2-asserts-early-and-often)
- [Part 3: One line at a time](#part-3-one-line-at-a-time)
- [Part 4: One def at a time](#part-4-one-def-at-a-time)
- [Part 5: Classes, and the whole program](#part-5-classes-and-the-whole-program)
- [Part 6: Names](#part-6-names)
- [The glance, as a checklist](#the-glance-as-a-checklist)


## Before we start

You have a Py File open, and someone asks you: is it right?

This book is about that moment.
You are the judge, and we are the people who wrote the file.
Our job is to make your verdict quick, and to make it accurate.

The best code is the most correct at a glance.
That means the most simple to review accurately,
while it meets a spec near our first guess of the spec.

So we measure one thing: your time to an accurate verdict.
We do not measure our time to write the code, nor the line count, nor how clever the code is.

A glance has a size.
It is one screen, read once, with no scrolling and no jump to another file.
Each time you must leave the lines in front of you, the glance is over.

**What we mean by a repair.**
A repair is a small change to how a Py File is written.
Most repairs leave the results the same, and make the page quicker to judge.
A few turn a quiet wrong answer into a loud stop.
Nothing need be broken first, since code that runs well can still be slow to judge.

Each section shows one repair, as a Before and an After, and then says what your glance gains.
Some of the repairs will look odd beside the Python you know.
These are the choices of a small shop, where a few people read, edit, and call the code.
Weigh each one by its gain, and keep the ones that earn their place with you.

Three trades come up again and again.

- We bend the spec a little, when a small bend buys a much quicker review.
- We count churn in tests as free, when we weigh two designs.
- We choose the concrete over the abstract.
  We name the five letters we mean, in the file, over a library call that answers for all of Unicode.

The book climbs from the simplest points to the least simple.
Inside each part, the most obvious point comes first.
Names come last, because names are the hardest sell.

| Part | Scale | Question you ask |
|---|---|---|
| 1 | a glyph | What did I see? |
| 2 | an assert | What is true at this line? |
| 3 | a line | What does this line do? |
| 4 | a def | Can I judge this def without leaving it? |
| 5 | a class, a program | Where did that value come from? |
| 6 | a name | How do I say this out loud? |


# Part 1: What the eye sees

## 1.1 A word survives a blur

**Before**

```python
names = []
ages = {}
```

**After**

```python
names = list()
ages = dict()
```

'[', '(', and '{' differ by a few pixels.
A word has a shape, and the shape survives tired eyes, a small font, and a quick scroll.
So where a word can replace a glyph, we use the word.
A literal that holds something, '[1, 2, 3]', stays as it is.

## 1.2 The same word, when we build a list from a loop

**Before**

```python
squares = [n * n for n in numbers]
```

**After**

```python
squares = list(n * n for n in numbers)
```

The word names what we build.
It is the same grammar as 'any(', 'sum(', and '"".join('.
'[' already means a literal, a subscript, and a slice, and that is enough work for one glyph.
We write 'set(', 'tuple(', and 'dict(' the same way.

## 1.3 Say which part of the dict we mean

**Before**

```python
if key in ages:
```

**After**

```python
if key in ages.keys():
```

A dict has three memberships: keys, values, and items.
A bare 'in' picks one of them in silence.
The After line also tells you that 'ages' is a dict, without a scroll up to where we built it.
A list, a tuple, or a set stays bare.

## 1.4 Stay with lists when we can

**Before**

```python
vowels = {"a", "e", "i", "o", "u"}

if letter in vowels:
```

**After**

```python
vowels = ["a", "e", "i", "o", "u"]

if letter in vowels:
```

A list prints in the order we wrote it, today and tomorrow.
A set prints in an order nobody chose.
You compare today's print against yesterday's, and a reorder is noise that hides a real change.

We reach for a set only to drop duplicates, to do set algebra,
or to test membership at a size that matters.
We sort a set before we print it.
Each list keeps one order, chosen once, with its reason.

## 1.5 Name the short list you can see

**Before**

```python
if after.isascii() and after.isalpha():
```

**After**

```python
if after in string.ascii_letters:
```

The Before line asks a library to decide.
You must recall what the library says for every character there is.
The After line names 52 letters, and you can go and count them.

One library test of ours, 'unicodedata.combining', said yes to 934 characters where we meant five.
Nobody saw that at a glance.
Before we swap a wide test for a narrow one, we prove the results are the same, and we say the count.

Mind one corner.
'in' on a str also finds an empty str, and a run of letters such as '"ba"'.
So 'after' here holds one character, and Part 2 shows how we say so in the code.

## 1.6 Spell a byte so the eye can read it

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

Lowercase hex digits blur into each other.
Our formatter lowercases hex in every string escape, so uppercase hex is not on offer.
Three-digit octal is our compromise for a control byte.
For a printable character, we write the character and let Python encode it.

## 1.7 Pad with a format spec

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

When we split an f-string across lines, each piece earns its own 'f' by holding a brace.
A piece with no brace is a plain string.

## 1.8 Paragraphs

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

A blank line separates one step from the next, as a paragraph break does in prose.
You see three steps before you read a word.
We put a blank line after the accumulators above all, so the setup stands apart from the loop.

Two smaller habits ride along.
We leave no trailing whitespace on any line.
We copy the shape of the nearest sibling in the same file:
its blank lines, its argument order, its comment position.

## 1.9 Wrap the halves of an 'and' or an 'or'

**Before**

```python
if x < 0 or x >= x_width and wrapping:
```

**After**

```python
if (x < 0) or ((x >= x_width) and wrapping):
```

The Before line makes you recall which of 'and' and 'or' binds tighter.
The After line shows the answer.
We wrap each compound half, and we wrap both when both are compound.

## 1.10 Comments

A comment sits where the eye already is.
We prefer a trailing comment to one marooned on a line of its own.

```python
# Walk the rows, and keep the paid ones

for row in rows:
    if row.paid:
        kept.append(row)  # keeps the order the rows came in
```

The mood follows the position.
A block comment is an order to the code below it: "Walk the rows".
A trailing comment says what its line does, led by the verb: "keeps the order".

Our window is 101 columns.
When a trailing comment will not fit, it drops to the line below, at the same indent.
We do not shorten a name to make room for a comment.

**A comment shows an instance.**

**Before**

```python
char_by_cap: dict[str, str]  # maps a key cap to a character
```

**After**

```python
char_by_cap: dict[str, str]  # '⇥': '\t'
```

The Before comment is precisely true, and the type already said it.
The After comment shows one real entry, and now you know what a key cap looks like.

**A comment says only what the code cannot.**
We comment the why, a surprise, a constraint, or a reference.
We write what is true now.
We make no claim about a future we cannot yet measure, so "a later change will" comes out.
We spell out an initialism at its first mention, 'Time-To-Live (TTL)'.
We join the two ends of a range with two dots: '1..4', 'F1..F12', '0x80..0xFF'.


# Part 2: Asserts, early and often

An assert is a sentence in the code that says "this is true here".
You read it and stop wondering.
Python checks it on every run, so the sentence stays true or the program stops.

We lean on asserts in every part of this book that follows.
So we begin with the two lines that protect them.

## 2.1 The first two lines of the file

```python
if not __debug__:
    raise NotImplementedError([__debug__])  # 'better python3 without -O than with -O'
```

Let us walk through it slowly.

**What '-O' does.**
Python has a switch, 'python3 -O'.
Under '-O', Python deletes every 'assert' before it runs the file.
The program still runs, and it runs on past every point where it used to stop.

**What '\_\_debug\_\_' is.**
It is a constant that Python sets for us.
It is 'True' in a plain run and 'False' under '-O'.
So 'if not \_\_debug\_\_:' asks one question: did someone switch our asserts off?

**Why the check is not itself an assert.**
We could have written 'assert \_\_debug\_\_'.
But '-O' would delete that line together with all the others.
This is the one check in the file that cannot be an assert, so it is an 'if' and a 'raise'.

**Why 'NotImplementedError'.**
The name tells the truth.
We built a program that runs with its asserts.
We never built the program that runs without them.

**Why '[\_\_debug\_\_]'.**
The square brackets hold what we observed.
The traceback then shows the value, and not only our opinion of it.

```
$ python3 -O demo.py
Traceback (most recent call last):
  File "/Users/jqdoe/demo.py", line 2, in <module>
    raise NotImplementedError([__debug__])  # 'better python3 without -O than with -O'
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
NotImplementedError: [False]
```

Hold on to that habit of showing the observed value.
Section 2.3 makes it a rule for every assert.

**Why the trailing comment, and why its quotes.**
The comment is a saying, in the cadence of the Tao of Python: "Beautiful is better than ugly."
Read the Tao with "python3 -c 'import this' |tail -n +3".
The quotes mark it as a proverb, and not as a description of the line.
The comment also rides inside the traceback, as you see above.
So the person who meets this stop reads the saying on the same screen, and runs without '-O'.

**What your glance gains.**
Every assert below these two lines is now part of the program.
You may trust each one as a fact about every run, not about some runs.

## 2.2 Hope and occasion

Python gives no names to the two halves of an assert.
We call them the hope and the occasion.

```python
assert hope, occasion
```

The hope is what we believe is true.
The occasion is what we want to see on the day the hope fails.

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
Someone must run the program again to learn the two numbers.
The After line prints both numbers the first time.

A container goes into the occasion as its length, 'len(rows)'.
Near a secret, the occasion holds a pathname or a length, and not the text.
'assert x is not None' stays bare, since the failed value could only be 'None'.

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

A string prints raw.
Its line breaks land in the log where people read them, and its edges vanish.
A tuple prints each item as Python would spell it, quotes and escapes included.

Inside a 'raise', the occasion is a list, as in section 2.1, and section 3.3 says why.

## 2.5 Assert only where Python will not catch it

**Before**

```python
assert key in ages.keys(), (key,)
age = ages[key]
```

**After**

```python
age = ages[key]
```

The subscript already raises 'KeyError', and the error already names the key.
The extra line cost you a line to read, and told you nothing new.

Two kinds of failure get two kinds of exception.
Bad input from a caller raises 'ValueError'.
A broken belief of our own raises 'AssertionError'.

## 2.6 Derive, then check, then extend the occasion

**Before**

```python
width = len(text)
height = area // width
assert width > 0, (width, height)
```

**After**

```python
width = len(text)
assert width > 0, (width,)

height = area // width
assert height > 0, (width, height)
```

Each assert follows the value it guards.
Its occasion holds only what exists by then.
The Before code divides by the width before it checks the width, so the assert never gets to speak.

## 2.7 A def keeps its own assert

Suppose a helper far below checks the same fact.
We keep our assert all the same.

Correct at a glance is local.
When you judge this def, you see this def.
An assert buried in another def is out of sight today, and a later edit may remove it.

## 2.8 Say whether we add or update

**Before**

```python
echo_by_decode[decode] = echo
```

**After**

```python
assert decode not in echo_by_decode.keys(), (decode, len(echo_by_decode))
echo_by_decode[decode] = echo
```

One line of Python means two different things: add a new key, or change an old one.
From the Before line, you cannot tell which we meant.
The After line says "add", and it stops the run when a key comes twice.

A count after the loop is weaker.
It tells us that some key collided, and never which.

The same care goes to any field whose old value means "not yet set".

```python
assert frame.stamp is None, (frame,)
frame.stamp = stamp
```

## 2.9 The canary: a number restated beside its use

A coal miner's canary falls over when the air goes bad.
A diff canary is an assert that falls over when someone changes a number far away.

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
You need not scroll to the top to learn what '\_3\_STRIKES\_' holds.
When someone changes the constant, every def that restates it stops, and each wants a fresh look.

Four habits follow.

- The canary is a bare assert. Its text already holds both sides.
- Nearly every constant number gets this treatment, even one with a single use far below.
- A new constant costs nothing. A second fact gets its own name, its own comment, and its own canary.
- We do not derive one constant from another. '\_2\_COLUMNS\_ = \_3\_COLUMNS\_ - 1' hides a number.

The same shape holds for a string constant.

```python
assert CURSOR_UP == "\033[" "A"
write = "\033[" "A"
```

The canary and the line it guards are spelled alike, piece for piece.
When you ask "where did that 'A' come from", you find the answer one line up.

## 2.10 Do not lean on a quiet corner of Python

**Before**

```python
backspaces = n * "\b"
```

**After**

```python
back_count = max(0, n)
assert back_count >= 0, (back_count, n)

backspaces = back_count * "\b"
```

When 'n' is negative, the Before line quietly makes an empty string.
That happens to be what we want.
But you may well believe that Python raises there, and judge the code on that belief.

The After code says what happens below zero.
The same goes for a slice past the end and for a negative index.

## 2.11 No guard against a branch nobody has seen

An assert states a fact we rely on.
A branch written for an input that no one has met is a different thing.
It adds lines to read and a path that no test walks.

We leave such a branch out, together with its comment.
Before we call a guard that kind, we search the code and the docs for the case it catches.


# Part 3: One line at a time

## 3.1 One thing that can fail, per line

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

The Before line can raise 'KeyError' in three places.
Before Python 3.11, the traceback names only the line, and all three places share it.
In the After code, every Python names the one subscript that failed.
Each step also has a name, for you to say and for a debugger to show.

## 3.2 Give a breakpoint somewhere to land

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
You can also say each step aloud: the strip, the join, the upper.

A 'yield' takes a named local for the same reason.

```python
strike = InputStrike(nano, frames=frames)
yield strike
```

The name also tells you what the def hands out.
We write a named inner 'def' in place of a 'lambda', again for the breakpoint.

## 3.3 Name a thing before we pass it on

**Before**

```python
pairs.append((key, value))
```

**After**

```python
pair = (key, value)
pairs.append(pair)
```

The Before line makes a thing and gives it no name.
People who think by speaking then have no word for it.
They cannot say to themselves what is going on, well enough to approve it or refuse it.

There is a second harm, and it is the worse one.
To the eye, '((x))' means '(x)', since a spare pair of parentheses changes nothing.
Here the inner pair changes everything: it makes one argument out of two values.
A '((' and '))' that does not mean '(' and ')' lies to the eyes, and it lies forcefully.
Section 6.1 shows how to find every one of them in a file.

One consequence reaches back to section 2.1.
An 'assert' takes its occasion bare, so a tuple there costs one pair: 'assert hope, (count,)'.
A 'raise' takes its occasion inside a call, so a tuple there would write '((' and '))'.
So a 'raise' holds what we observed in a list: 'raise ValueError([count])'.

A pair that sits apart, as in 'print((a, b), end="")', troubles the eye far less.
Even so, '[a, b]' is the easier read there, when the def we call is content with a list.
A def that asks for a tuple has its reasons, such as never sharing a list that someone may change.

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

The Before line makes you ask: why 1, and not 0, or -1?
You must leave the def to learn what slot 1 holds.
The After line shows two slots, and names the one we read.

## 3.5 First argument by position, the rest by keyword

**Before**

```python
resized = resize(image, 640, 480)
```

**After**

```python
resized = resize(image, width=640, height=480)
```

Which number is the width?
The Before line sends you to the def to find out.
The After line reads without the def.

Three more gains come with it.
A changed signature now fails loud, where two swapped positions would rebind in silence.
A search for 'width=' finds every call that sets a width.
The first argument reads as the subject of the sentence.

We let the line wrap when the keywords make it long.
A builtin that refuses keywords keeps its positions, as in 'max(0, n)'.
A newer parameter goes last, so the change that adds it only appends.

A wrapper lists first what it forwards, in the order of the call it forwards into.
What the wrapper adds for itself comes after.

## 3.6 Say which side of a coordinate we mean

**Before**

```python
if x == x_width:
```

**After**

```python
if x >= x_width:
```

A column or a row lies on a line of numbers.
'==' tests one point on that line and says nothing of the points past it.
We know whether we mean "at or beyond" or "at or before", and when we know, we say.

For exactly one column past the width, a chain says so.

```python
if x_width < x <= (x_width + 1):
```

A compare of two whole positions, 'free_xy != fitted_xy', asks "the same place?", and stays.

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

A name may be assigned again only in this one pattern: a default, then an override of the same thing.
You see the usual answer first and the special cases after.

With two cases only, one conditional expression does the work.

```python
cap = lstrip if lstrip else echo[-1:]
```

We do not nest one conditional expression inside another.
When a chain of 'if' and 'elif' loses a branch, we choose its shape afresh.
Three lines may now be one.

## 3.8 An 'else' that says what it expects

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
On the day a third tag arrives, the Before code treats it as '"HW"' and tells nobody.
The After code stops and names the stranger.

The short arm goes first, so the 'else' never comes out tiny and far below.
A true complement needs no assert: 'next_xo = "O" if (xo == "X") else "X"'.

When the tags are many, a dict that raises on a stray tag reads better than a chain of 'elif'.

```python
ask = ask_by_tag[tag]  # raises KeyError on a stray tag
```

## 3.9 Arms that cannot overlap stand apart

**Before**

```python
if not taken:
    held_strikes.append(strike)
elif is_arrow:
    arrows.append(strike)
```

**After**

```python
# Hold what we did not take

if not taken:
    held_strikes.append(strike)

# Keep each Arrow we took

if is_taken_arrow:
    arrows.append(strike)
```

In the Before code, the second arm carries a hidden "and taken" down from the first.
In the After code, the flag's name holds that fact.
Each paragraph reads alone, under its own comment.

We put the arms in the order the cases arrive.

## 3.10 A list we grow only to sort it

```python
sortables = list()
for title, href, when in unsorted_triples:
    sortable = (when, title, href)
    sortables.append(sortable)  # ('2026-11-11', 'Home', '/home')

sortables.sort(reverse=True)

title_href_when_triples = list()
for when, title, href in sortables:
    title_href_when_triple = (title, href, when)
    title_href_when_triples.append(title_href_when_triple)
```

The sort keys go first in each tuple, and the payload goes last.
Then a plain '.sort()' does the work, with no 'key=lambda' to hide which fields it sorts by.
One example value rides as a trailing comment on the line that builds it.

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

Both lists are kept in arrival order, so the least of each is at its front.
The Before code walks every item twice to find what two items already tell.
The After line is one line to review, and 'default=' says the empty case in the builtin's own word.

Before we walk a whole list, we ask whether a first, a last, or a field already held would do.


# Part 4: One def at a time

## 4.1 A docstring is one line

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

Lots of people read only the first line.
We write for those people.
A second thought goes into a comment beside the code it explains.

## 4.2 A docstring leads with the effect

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

When you see "Return" first, you believe the def changes nothing.
So "Return" opens the docstring of a pure def only.
A def that appends, stamps, writes, or deletes opens with that verb,
and what it returns follows "and".

The After line also fixes the tense.
The caller does the writing, later, so the stamp is a promise.

## 4.3 Fewest parameters

**Before**

```python
def fetch_page(url, host):
```

**After**

```python
def fetch_page(url):
    host = url_to_host(url)
```

Each parameter is a question you ask at every call: what goes here, and is it right?
A quick recalculation at the point of use removes the question.

We ask the same thing in reverse of a def we already have.
A parameter that takes one value at every call is a constant with extra steps.

## 4.4 No default arguments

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

A default is the def inventing a fact that belongs to its caller.
At the Before call, you cannot see that a 3 is in play.
A caller who forgets the argument gets a quiet success in place of an error.

This rule fits code that a few people read, edit, and call.
An API that strangers call is the exception, and so is a mirror of a library's own signature.
Each exception wants its reason in a trailing comment.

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
The Before call does not say, and 'True' cannot say.
The After call names the one failure it will forgive.

A bool is fine as a result.
As a parameter, it says yes or no, and never says to what.
A tuple that holds zero items or one item still says more than 'False' or 'True'.

## 4.6 An absent callable is 'None'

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

The Before code invents a def whose only job is to stand for "no def".
The After code says it in Python's own idiom: falsey when the def is absent, its answer when present.
This is for an absent def only.
An absent list is still an empty list, 'list()', and not 'None'.

## 4.7 Inputs, then 'self', then effects

```python
def keep_one_byte(self, data, nano):
    """Stamp the Byte, and keep it"""

    assert len(data) == 1, (len(data),)

    kept_bytes = self.kept_bytes
    kept_nanos = self.kept_nanos

    kept_bytes.append(data)
    kept_nanos.append(nano)
```

The def reads in three paragraphs.
First it checks what came in.
Then it gathers what it needs from 'self', each attribute once.
Then it acts.

Once you trust the first two paragraphs, you can judge the third alone.
We compute before we cause a side effect.

A clock read or an environment lookup is a parameter the signature did not declare.
We bind it near the top, beside the argument asserts, where parameters live.

## 4.8 A field sampled at entry keeps its name

```python
place = self.place  # as it stood at entry
```

A local with the field's own name means the state at entry, all through the def.
A value sampled later takes another name, such as 'next_place'.
You then know which moment each mention speaks of.

One hazard: a mutable object.
'place = self.place' shares the live object, so a loop that changes it changes 'place' too.
In such a def we say 'self.place' for the live one, or we clone the entry state.

One exception: a container that we fill through its local.
'held_strikes = self.held_strikes', then 'held_strikes.append(strike)', keeps the field's name.
A container has an identity, and no entry state to speak of.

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
frames = list()
rest = data

while rest:
    assert len(frames) < len(data), (len(frames), len(data))

    frame, rest = take_one_frame(rest)
    frames.append(frame)
```

To judge the Before def, you must hold a stack of calls in mind.
Does it end?
The answer hides in how 'take_one_frame' shrinks its input.

The After code keeps the helper that returns what is left over, and loops in the caller.
It gives a plain answer for empty 'data' too: no frames.
Its assert names the bound that the recursion was hiding.

## 4.10 A def goes right below its first caller

```
def main
def load_rows        # main calls it first
def row_to_price     # load_rows calls it first
def print_report     # main calls it next
```

You meet a call, wonder, and find the def just below.
The file reads top down, like a story.

A helper with several callers follows the same idea.
When its callers sit close together, it goes below the last of them.
When its callers sit in different sections, it goes below the lowest section that uses it.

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

The Before code is right only when no caller sends the same Shift twice.
You must leave the def and read every caller to be sure.
Worse, you must be sure of every caller to come, and forever cannot be reached.

The After code is right for any input, and you can stay where you are.

When we cannot make a def immune, we assert the trust at its top.
We put the value in the occasion, and we write a test that sends the bad input.

## 4.12 When the fact lives in another class, loop and limit

Sometimes a loop ends only because of a fact about some other class.
No amount of reading here can confirm that fact.

So we write the code for the case we call impossible.
We bound the loop with an assert whose number you can check.
The def is then correct at a glance, whatever the other class does.

## 4.13 Tolerate one named failure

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
It also forgave a refused login, a crashed server, and a missing host.
The caller printed the healthy line for all of them, and the failure escaped review for a long while.

The After code forgives one failure, by name, and lets every other one raise.
Its test then sends a different failure through, and watches that one surface.

## 4.14 A generator does not drop an item in silence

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

A caller counts on the stream it was promised.
A 'continue' in a yield loop removes an item, and nothing in the caller shows it.
So the loop yields first, or the docstring says what it swallows.

"No caller of today is hurt" means harmless.
It does not mean correct.

## 4.15 Let a step diagnose itself

```python
print(f"kept {len(kept_rows)} of {len(rows)} rows from {pathname}")
```

A filter or a fetch prints how many it kept, out of how many, and from where.
Then 'kept 0 of 9 rows' explains itself, with no second run.

When a script exists to tell us about timing, each important step prints two stamps.
One is absolute, the time on the wall.
One is relative, the time since the step before.

## 4.16 Four questions for a def that waits on input

A def that reads the keyboard can pass every test we fake, and then meet a real person.
So we ask four questions of it, and we test each one against the real program.

- What is already in the pipe, typed ahead before we launched?
- What comes too fast, pasted or held down?
- What never comes?
- What comes when there is no terminal at all?

When a timeout makes such a test too slow to run, we copy the source with a smaller constant.
The canary of section 2.9 shows each place to change in the copy.


# Part 5: Classes, and the whole program

## 5.1 Say frozen or not, each time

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

Every dataclass spells 'order=' and 'frozen='.
A frozen object is the same at every line that mentions it, so one glance covers them all.
A class that cannot be frozen says so, and says why, on the field that changes.

## 5.2 A stored mutable must earn its place

Each stored value that changes is one more thing to keep true.
You must ask, at every line: is it up to date here?

So when we can measure a value from the record, we measure it.
We keep a mutable only when it is the data itself, or a mark of how far someone has read.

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
Which defs did we override, and which do we still share, and what do they call?
The After class holds a 'Screen' and calls only its public defs.
What it does is all on the page.

We inherit only when the subclass keeps the contract of every public def.

## 5.4 An object means what its class says

Suppose a class holds one frame, and we need to hold two.
It is tempting to stuff the second frame into a spare field.
A comment then explains: "holds a whole frame here, not a header".

That comment is the tell that the type is wrong.
In any other def, you trust the class to mean what it says.
We give the holder an honest shape instead, such as a tuple of frames.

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
The answer sits in one line, far away, that changed a global.

In the After code, each call names the object it writes through.

## 5.6 Call syntax is a contract

'thing.width' promises cheap.
'thing.fetch_width()' admits a cost.
We spend the '()' where real cost is spent, and we do not hide a fetch behind an attribute.

Likewise, 'self.' claims that a call depends on the instance.
So a static method is called as 'Class.method(...)'.

## 5.7 A cache keys on spelling

```python
@functools.lru_cache(maxsize=None)
def area(width, height):
    return width * height
```

```python
area(2, 3)
area(2, height=3)
```

Those two calls mean the same thing, and the cache keeps two entries for them.
A cache keys on how we spell the call, and not on what the call means.

So a cached def gets exactly one legal spelling.
A thin wrapper in front, with no cache, takes the loose spellings and passes on the one.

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
Nothing on the page shows which way it is set.
The After line is flipped by an edit, and the history of the file records each flip.

## 5.9 Fail fast when we load, not softly as we go

**Before**

```python
port = config.get("hosts", dict()).get(name, dict()).get("port", 80)
```

The Before line reads a missing key as a quiet empty.
It blends "absent" with "present and empty", and a typo in the config becomes port 80.
We check the shape of a config once, at load, with asserts, and then use plain subscripts.

## 5.10 A new dependency climbs a ladder

The rungs, cheapest first:

1. a standard library call the file already makes
2. a standard library call it does not make yet
3. one newer than the oldest Python we run on
4. a package already installed where the code runs
5. a new package to install
6. a new package to distribute

Each rung wants a reason the rung below could not give.
Every import is a place you may have to go.

## 5.11 Small matters of the whole program

- We order columns and fields by what you judge a row by, with the noise last.
- We prefer the oldest spelling that works on every Python we run on.
- We write no '# type: ignore'. A line the type checker rejects is a line to reshape.
- A 'breakpoint()' we ship on purpose is an invitation: halt, and let a person look.
- We write a '.json' file of ours with one fixed set of 'json.dumps' options.
  Each change then shows as a small diff.


# Part 6: Names

This part is the hardest sell, and we know it.
Our names run long.
Some carry underscores in odd places.
A few look like a verb where you expect a noun.

Here is the case in one line.
A name is the only part of the code that you say aloud.
Every rule below serves three acts:
to say the name, to search for the name, and to tell it from its neighbors.

## 6.1 An aspect is a search

We often speak of an aspect of a file.
It is the slice of lines that one search shows.

```
grep -nE 'class |def ' file.py
```

That one shows the outline: every class and def, in file order.

```
grep -nE '[(][(].*[)][)]' file.py
```

That one shows each thing we made and passed on without a name, as in section 3.3.

When you work this way, you find only what a search can find.
So the rest of this part asks one thing of each name: does it search well?

## 6.2 Two words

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

Two more gains.
A typo in a two-word name is almost never another real name,
so Python or the type checker catches it.
A longer word keeps its shape under a blur, as 'tag' does beside 't'.

The pressure to shorten is real, and line length is never the reason to give in.
One limit: a local that lives in a few neighboring lines may keep a short name.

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
Here is what it buys.
When you see 'encode' twenty lines down, you know where it came from, without scrolling up.
And nobody had to invent a word, so nobody has to learn one.

A derived value is its source plus the smallest qualifier, as in 'query_names_set'.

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
In the Before code, you must first find the nearest assignment above.

The same holds across a file for the name of a def.
You search a def name and expect one behavior.
Two classes that each give 'take_strikes' a different job make that search lie.

A suffix can keep two kinds of work apart in one file.
Our defs that speak of a place on screen end in '_place' or '_area',
as in 'is_writable_place' and 'has_much_area'.

## 6.5 The wrap: when the good name is already spent

```python
encode = head.encode()
_encode_ = tail.encode()
```

Sometimes a second value has the same shape as the first, and the plain name is taken.
When a fresh word exists, we use it.
When none comes to mind, we wrap the plain name in underscores and move on.

Read the wrap as a name under stress.
It says: "a second 'encode', and I had no better word".
It does not mark a type, and it does not mean private.

Later, a better word often turns up, and a sweep replaces the wrap.
The words that most often rescue us say what differs: 'next_', 'now_', 'early_', 'late_', 'alt_'.

The wrap is symmetric on purpose.
A lone trailing underscore, 'encode_', is easy to misread, and hard on dyslexic readers above all.
One name does end that way with our blessing, a name that rhymes with its value:
'vw\_ = f"{major}\_{minor}\_"'.

The wrap does not travel.
It lives in the one scope that holds the collision.
A caller that receives the value names it fresh, for what it holds there.

## 6.6 '_' for the one item of a comprehension

**We like**

```python
matches = list(_ for _ in strikes if (_.tag == tag))
```

**We do not like**

```python
firsts = list(c for (_, c) in enumerate(cells) if (_ == 0))
```

In a one-name comprehension, '_' reads as "each one".
It keeps a short name such as 't' away from a neighbor such as 'tag'.

In a tuple slot, '\_' means "thrown away".
To read it afterward makes the code say one thing and do another.
And '\_' stays inside its own line.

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
A set is the rare one, so it pays with a suffix, and then needs no scroll up to its declaration.
The suffix is a small tax that nudges us back toward a list.

Tuples of a known size take their arity: 'pair', 'triple', 'title_href_pairs'.
We spell 'length', not 'len', in a name.
'open_length' reads as a number, and 'open_len' reads as a function about to be called.

We keep the name 'lines' for a list of strings, the rows of a text.
A list of anything else takes a noun of its own, such as 'records'.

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

## 6.9 '_if' and '_else'

```python
def key_caps_if(data) -> str:
    """Say which Key Caps sent these Bytes, if we know them"""
```

```python
def find_frame_else(data) -> Frame | None:
    """Find the first whole Frame, else None"""
```

A name that ends in '_if' warns that the result may be empty.
A name that ends in '_else' warns that the result may be 'None'.
The caller reads the warning at the call,
and writes the 'if' or the 'else', without a visit to the def.

'_if' is a convention and no law.
It marks a promise kept only under some conditions.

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

The name of the pair lists its fields, in the order the tuple holds them.
When you meet 'title_href_pairs' far below, you can unpack one without looking back.

## 6.11 A flag names every fact it tests

**Before**

```python
is_arrow = taken and (caps in arrow_caps)
```

**After**

```python
is_taken_arrow = taken and (caps in arrow_caps)
```

Go back to section 3.9.
Its two arms stood apart because the second name said "taken".
You saw at a glance that it could not overlap 'not taken'.

This is a judgment for each name, and not a rule to pile up facts.
We keep a fact that still tells this name from its neighbors.
We drop a fact that no longer does.

## 6.12 A new name is drafted, then chosen

A name that follows a pattern already in the file needs no debate.
A name that follows no pattern is a new word in the language of the file.

So we draft the new thing under a placeholder, '\_xx\_'.
We make it run.
Then we set two or three candidate names side by side, and pick one aloud.

A name chosen after the thing works is a name for what the thing turned out to be.


# The glance, as a checklist

Before we hand you a Py File, we read it as you will.
Each search below shows one aspect to check by eye.

```
grep -nE 'class |def ' file.py              # the outline, in story order
grep -nE '[(][(].*[)][)]' file.py           # a thing passed on without a name
grep -nE '\[[^]]* for [^]]* in ' file.py    # a list built behind a glyph
grep -nE '[a-z_]\[-?[0-9]\]' file.py        # a tuple slot read by number
grep -nE '\b(\w*_)?[xy] [=!]= ' file.py    # one point of a coordinate
grep -nE 'assert [^,]*$' file.py            # no occasion: a canary, or a gap
```

And one question, asked of every def.

Can you judge it right, on one screen, without leaving it?

⚠️ ↑↑↑ Above written by Claude·Ai, reviewed by almost no living people

<!--

# posted as:  https://github.com/pelavarre/pylitfun/blob/main/docs/py-file-repairs.md
# copied from:  git clone https://github.com/pelavarre/pylitfun.git

-->
