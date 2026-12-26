## What remains when the light goes out

The power fails in the middle of the harvest account. The list in the RAM is gone. The notebook on the shelf is still there. A **file** is the notebook of the program. A text file consists of characters in lines, and every line ends with an invisible `\n`. This little character is behind half of all the wrong answers in this chapter.

## Which door do you go in by?

| Mode | If the file exists | If it does not |
| `r` | begins at the start | error |
| `w` | **empties it** | makes it |
| `a` | goes to the end | makes it |
| `r+` | begins at the start | error |
| `w+` | **empties it** | makes it |
| `a+` | goes to the end | makes it |

With `r` one may only read, with `w` and `a` only write; the plus sign allows both.

`w` is the dangerous one. The contents vanish on opening, before you have written a single letter.

::: Choose the mode
? (a) Add today’s temperature to a list of the whole year. (b) Read a poem. (c) Write a new report over the old one.
(a) The old lines must stay.
= (a) 'a', (b) 'r', (c) 'w'
:::

## Writing

```py keep
with open("farm.txt", "w") as f:
    f.write("Monday 40 kg\n")
    f.write("Tuesday 35 kg\n")
    f.writelines(["Rain\n", "No work"])
with open("farm.txt") as f:
    print(f.read())
---
Monday 40 kg
Tuesday 35 kg
Rain
No work
```

`write` and `writelines` do not add any `\n`. If you forget it, everything sticks together. And `write` takes only strings: `f.write(str(40))`.

`with` closes the file by itself, even if an error happens. With `open` and no `with` you must write `f.close()`, otherwise the last lines may still be in the buffer and not on the disk.

## Reading: three spoons

| Call | Gives |
| `read()` | everything as one string; `read(5)` the next 5 characters |
| `readline()` | the next line, with its `\n` |
| `readlines()` | a list of all remaining lines |

```py keep
f = open("farm.txt")
print(f.read(6))
print(f.readline())
print(f.readlines())
print(repr(f.read()))
f.close()
---
Monday
 40 kg

['Tuesday 35 kg\n', 'Rain\n', 'No work']
''
```

Read this output as a detective. After `read(6)` the reader stands behind *Monday*. `readline` delivers only the **rest** of the line, and the empty line below comes from two line ends: one from the file and one from `print`. At the end nothing is left: an empty string, no error.

## tell and seek

`f.tell()` says at which byte you stand, `f.seek(n)` goes there. `f.seek(0)` winds back to the beginning. If a second loop over the same file finds nothing, it was forgotten.

::: Where are we?
? A file begins with the line “Ravi scored 90”. After one `readline()`, what does `tell()` say?
R-a-v-i is 4, a blank, scored is 6, a blank, 90 is 2: together 14.
The \n belongs to the line: 15.
= 15 in Linux; Windows stores the end of the line as two bytes and says 16
:::

## Three functions, and you can do nearly all

**Count lines with a property**

```py keep
def lines_with(letter):
    n = 0
    with open("farm.txt") as f:
        for line in f:
            if line[0] in letter:
                n += 1
    return n
print(lines_with("MT"))
---
2
```

**Count a word**

```py keep
def count_word(w):
    n = 0
    with open("farm.txt") as f:
        for x in f.read().split():
            if x.lower() == w:
                n += 1
    return n
print(count_word("kg"))
---
2
```

**Count kinds of characters**

```py keep
v = d = 0
with open("farm.txt") as f:
    for ch in f.read():
        if ch.lower() in "aeiou":
            v += 1
        elif ch.isdigit():
            d += 1
print(v, d)
---
9 4
```

The decision is always the same. Is it about lines? `for line in f`. About words? `read().split()`. About characters? `for ch in f.read()`.

::: Lines, words or characters?
? (a) How many lines end in a full stop? (b) How often does “the” occur? (c) How many capitals are there?
In (a) take off the line end first: line.strip()[-1] == "."
= (a) lines, (b) words, (c) characters
:::

`split()` cuts at blanks only. “the,” with a comma is not equal to “the”. If the question speaks of “the word The or the”, use `lower()`. If it says nothing, state your assumption.

## Copying with a filter

“Copy all lines that do not contain the letter a into another file.” Open both in one `with`:

```py keep
with open("farm.txt") as f, \
     open("new.txt", "w") as g:
    for line in f:
        if "a" not in line:
            g.write(line)
print(open("new.txt").read())
---
No work
```

The `\n` travels along inside `line`; do not add a second one.

## Traps in one line each

- Using a relative path: the file must lie in the folder in which the program runs. `"C:\\data\\farm.txt"` is an absolute one.
- Going through `f.read()` with `for line in …`: this gives characters.
- `line == "Rain"` is never true as long as the `\n` hangs on it. `line.strip()` helps.
- An empty line has `line[0]` equal to `"\n"`, but `"".strip()[0]` is an IndexError.

## The notebook of your grandmother

Ask her for a recipe, a song or a story in her own words and type it, one sentence a line. Then let your program report: how many lines, how many words, which word comes most often, which line is the longest. Add the date with mode `a`. Every week a new piece. In March, when the board examination is over, you will have a file that does not lose its value when the syllabus changes.
