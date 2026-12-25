## 7 and "7" are not the same thing

One is a number you can count with. The other is a mark on paper that happens to look like a number. On the screen they look alike, and that is why this causes so much trouble.

```py
print(7 + 7)
print("7" + "7")
print("7" * 3)
---
14
77
777
```

With numbers, `+` adds. With strings it joins (*concatenates*). The kind of value is its **data type**.

| Type | For | Examples |
| `int` | whole numbers | 32, 0, -5 |
| `float` | numbers with a point | 1.85, -0.5, 4.0 |
| `str` | text | "Tralee", "32", " " |
| `bool` | yes or no | True, False |

Ask yourself: **will I ever calculate with it?** An Eircode, a phone number, a jersey number that is only a label: all of these are strings. If you stored 0871234567 as a number, the first zero would be gone.

## Changing the type

`input()` always gives you a string, whatever the user types. To count with it, you have to **cast** it.

```py
# input: 13
text = input("How old are you? ")
age = int(text)
print("Next year you will be", age + 1)
```

There is also `float("2.5")`, and in the other direction `str(13)`. Python refuses if the text does not look like a number: `int("thirteen")` stops with a `ValueError`. And `int(4.9)` is 4. It cuts and does not round.

## Letters in numbered boxes

A string is a row of characters, counted from 0, spaces included.

!cells B a l l i n a | “Ballina” has 7 characters with the indexes 0 to 6.

A **slice** takes out a piece: `word[start:stop]`. It begins at *start* and ends just before *stop*.

```py
town = "Ballina"
print(town[0], town[-1])
print(town[1:4])
print(town[:4] + "y" + "haunis")
print(len(town), town.upper())
---
B a
all
Ballyhaunis
7 BALLINA
```

There is a neat way to see it. Put the numbers on the *gaps* between the letters, not on the letters. Then `[1:4]` means: cut at gap 1, cut at gap 4, keep what is between. And the length of the slice is simply 4 − 1 = 3.

::: A slice question
? place = "WATERFORD". What is place[5:9], and what is place[2]?
W0 A1 T2 E3 R4 F5 O6 R7 D8
from 5 up to 8: F, O, R, D
= "FORD" and "T"
:::

## Every letter is a number in disguise

The computer stores codes. A is 65, B is 66, and so on up to Z at 90. The small letters begin at 97. That explains something odd: when Python sorts words, *Zebra* comes before *apple*, because 90 is smaller than 97.

`ord("A")` tells you the code and `chr(66)` turns it back into a letter. To find the code of the letter M without a computer: M is the 13th letter, so it is 12 steps after A, and 65 + 12 = 77.

## Three kinds of error

- **Syntax error.** A quotation mark or a bracket is missing, and nothing runs at all.
- **Run-time error.** The program starts and then stops: `"5" + 5` gives a `TypeError`.
- **Logic error.** It runs to the end and the answer is wrong. Python cannot tell you about this one. Only a test can.

## A small tool

Make initials from a full name. What will it do with *Mary Mac Donagh*?

```py
name = "Mary Mac Donagh"
initials = ""
for part in name.split():
  initials = initials + part[0]
print(initials)
---
MMD
```

`split()` cuts the text at the spaces and gives you a list. This is the sort of thing you use when real people type into your program.

## Check yourself

1. What type is `"3.5"`, and what type is `3.5`?
2. word = "HURLING". What is word[0:4]?
3. What does `int("4") + 6` give, and what does `"4" + "6"` give?

*Answers: 1. str and float. 2. HURL. 3. 10 and the string "46".*
