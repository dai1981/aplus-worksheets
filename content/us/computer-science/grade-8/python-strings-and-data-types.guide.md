## A string is a chain of characters

Each character has its place. The counting starts at 0, exactly as in a list. A **space counts, too.**

!cells P y t h o n | The string "Python" has 6 characters with the indexes 0 to 5.

```py
w = "Python"
print(len(w), w[0], w[5], w[-1])
print(w[1:4])
print(w[:2], w[2:])
---
6 P n n
yth
Py thon
```

**Slices** follow the rule from *range*: the start is in, the end is out. So w[1:4] gives the places 1, 2, 3.

*A trick:* think of the numbers as cuts **between** the letters: | P | y | t | h | o | n |. From cut 1 to cut 4 there are three letters. The length is always end − start.

::: Cut it out
? s = "NOTEBOOK". What are s[0:4], s[4:], and s[2:5]?
N0 O1 T2 E3 B4 O5 O6 K7
= NOTE, BOOK, TEB
:::

## You cannot change a letter

`w[0] = "J"` gives an error. Strings are fixed (*immutable*). Build a new one instead:

```py
w = "Python"
w = "J" + w[1:]
print(w)
name = "ada"
name.upper()
print(name)
name = name.upper()
print(name)
---
Jython
ada
ADA
```

Look at the middle: *upper()* made a new string, but nobody kept it.

## Useful tools

| Tool | Result for s = "banana" |
| `s.upper()` | "BANANA" |
| `s.count("a")` | 3 |
| `s.find("n")` | 2 (the first place; −1 if not there) |
| `s.replace("a", "o")` | "bonono" |
| `"nan" in s` | True |
| `"a,b,c".split(",")` | ["a", "b", "c"] |

## Letter by letter

```py
text = "Hello World"
vowels = 0
back = ""
for ch in text:
    if ch in "aeiouAEIOU":
        vowels = vowels + 1
    back = ch + back
print(vowels)
print(back)
---
3
dlroW olleH
```

Why does it turn around? Each new letter is put **in front** of what we have already.

::: Is it a palindrome?
? How would you check whether a word reads the same backward, such as LEVEL?
Turn it around and compare.
= *if word == back:* (First make it all lower case, or "Anna" would fail.)
:::

## Every value has a type

| Type | Examples | You can … |
| **int** | 7, −3, 0 | count, calculate exactly |
| **float** | 2.5, 7.0 | measure |
| **str** | "7", "Hi", "" | glue, cut |
| **bool** | True, False | decide |

*Zip codes and phone numbers are strings!* You never add them up, and 02134 would lose its zero as an int.

::: The right type
? (a) number of children (b) height in feet with a decimal (c) license plate (d) "Is the light on?"
= (a) int (b) float (c) str (d) bool
:::

## Casting: change the type

```py
print(int("42") + 1)
print(str(42) + "1")
print(int(7.9))
print(round(7.9))
print(float("3"))
---
43
421
7
8
3.0
```

- `int(7.9)` **cuts off**. It does not round.
- `int("7.9")` and `int("seven")` crash with a **ValueError**. For the first one take *int(float("7.9"))*.

::: What comes out, or does it crash?
? (a) "5" + "5" (b) "5" * 3 (c) "5" + 5 (d) int("5") + 5
= (a) "55" (b) "555" (c) it crashes: text and number do not go together (d) 10
:::

## Put text and numbers together

```py
name = "Kim"
score = 17
print("Player " + name + ": " + str(score))
print(f"{name} has {score / 20:.0%}")
---
Player Kim: 17
Kim has 85%
```

The second way is called an **f-string**: an f in front of the quotation marks, and the variables in curly brackets. You need no *str()* any more.

## Comparing strings

`"apple" < "banana"` is True, because Python goes by the alphabet. But careful:

```py
print("Zebra" < "ant")
print("10" < "9")
print(10 < 9)
---
True
True
False
```

Capital letters come *before* small ones (you will see why in the unit on ASCII). And "10" comes before "9" because only the first character is compared: 1 before 9. That is why file names like *photo10* jump in front of *photo9*.

**Project: a password checker.** Ask for a password. Report (1) if it is shorter than 12 characters, (2) if it has no digit (try `ch.isdigit()`), (3) if it contains the name of the user. Do you see that you need a loop, a counter, *in*, and *len*?
