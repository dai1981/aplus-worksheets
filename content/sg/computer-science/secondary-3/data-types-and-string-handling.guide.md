## One value, four costumes

What is 7? A whole number, a price, a character on a car plate or the answer to a question? Python wants to know, because each type behaves in its own way.

| Type | Example | Plus sign means |
| int | 7 | 7 + 7 is 14 |
| float | 7.0 | 7.0 + 7 is 14.0 |
| str | "7" | "7" + "7" is "77" |
| bool | True | not used for adding |

If you are not sure, ask: `print(type(x))` tells you. It is one of the fastest ways to find a mistake.

::: Choose the type
? A form asks for a postal code, a height in metres and whether you can swim.
postal code: 018956 starts with 0, so str
height: 1.62 has a decimal part, so float
swimming: yes or no, so bool
= str, float, bool
:::

## Changing the costume

`int("42")` gives 42, `str(42)` gives "42", `float("3.5")` gives 3.5. Two surprises:

```py
print(int(7.9))
print(int("4") + 4, "4" + str(4))
print(float(7))
---
7
8 44
7.0
```

`int()` does not round. It cuts. And `int("3.5")` is an error, because "3.5" is not a whole number in writing. Use `float()` first.

## A string is a row of numbered boxes

Take the word MERLION.

!cells M E R L I O N | The numbers below the boxes are the indexes. They start at 0.

- `word[0]` is M, `word[3]` is L.
- `len(word)` is 7, but the last index is 6.
- `word[-1]` is N: minus numbers count from the back.

`word[7]` is an error. *Seven letters, last index six* is worth remembering.

## Slices: think of the cuts

Imagine the numbers as cuts **between** the letters. `word[2:5]` cuts at 2 and at 5 and takes what lies between: R, L, I. So the start is included, the stop is not, and 5 − 2 = 3 letters come out.

```py
word = "MERLION"
print(word[2:5], word[:3], word[3:])
print(word[-4:], word[::-1])
---
RLI MER LION
LION NOILREM
```

Leave out the start for "from the beginning", leave out the stop for "to the end". `word[:3] + word[3:]` is always the whole word again.

::: What is code[4:7]?
? code = "3E2-SCI-07"
index 0 to 3: 3, E, 2, -
index 4, 5, 6: S, C, I
stop before 7
= SCI
:::

## Methods worth knowing

| Method | What it gives |
| .upper() .lower() | all capitals, all small letters |
| .isdigit() .isalpha() | True if there are only digits, only letters |
| .startswith() .endswith() | True or False |
| .find("a") | the first index, or -1 if it is not there |
| .split() | a list of the parts |
| .format() | text with values put in |

They do not change the string. They give you a **new** one. The line `name.upper()` alone does nothing you can see. Write `name = name.upper()`.

## Checking a car plate

```py
plate = "SBA1234A"
letters = plate[:3]
digits = plate[3:-1]
print(letters.isalpha(), digits.isdigit())
print("{} has {} characters".format(plate, len(plate)))
---
True True
SBA1234A has 8 characters
```

With slices and two small questions you have written a *format check*, which is part of the unit on validation.

## In a spreadsheet it is different

Spreadsheets count characters from **1**. `=MID("MERLION", 3, 3)` gives RLI, while Python writes `word[2:5]`. In Excel the last number is *how many*, in Python it is *where to stop*. Paper 2 has both in one sitting, so say to yourself which world you are in.

## Practise with your own name

Write your name in boxes and number them. Then find a slice that gives the first two letters, the last two, and every second one (`name[::2]`). Check with Python.
