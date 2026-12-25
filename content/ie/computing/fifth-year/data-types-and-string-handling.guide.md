## Is this an Eircode?

Every address in Ireland has its own code of seven characters: three for the area, a space, four for the door. `F91 K7X2` could be one. A shop wants to refuse nonsense before it prints a label. That small job needs nearly everything that is in this unit.

What must be true?

1. Without spaces there are exactly 7 characters.
2. The first is a letter.
3. The next two are digits (with a single exception, D6W in Dublin).
4. The last four are letters or digits.

```py
def looks_right(code):
  code = code.replace(" ", "").upper()
  if len(code) != 7:
    return False
  if not code[0].isalpha():
    return False
  if not (code[1:3].isdigit() or code[:3] == "D6W"):
    return False
  return code[3:].isalnum()

for test in ["F91 K7X2", "f91k7x2", "D6W A123", "91F K7X2", "F91 K7X"]:
  print(test, looks_right(test))
---
F91 K7X2 True
f91k7x2 True
D6W A123 True
91F K7X2 False
F91 K7X False
```

Look at the first line of the function. It *tidies up* before it judges. People type small letters and forget spaces, and that is no reason to scold them.

`True` here means *it has the right form*. Whether a house has that code, only the official list knows. This difference, between **valid** and **correct**, comes back in the unit on testing.

## The types

| Type | Python | Remember |
| integer | int | whole, as large as you like |
| real | float | only about 16 exact digits |
| Boolean | bool | True, False, with capitals |
| character | (a str of length 1) | other languages have a type of their own |
| string | str | any length, even "" |
| date | from the module *datetime* | not a string that looks like a date |
| array | list | many values under one name |

## Floats are only nearly right

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3)
---
0.30000000000000004
False
True
```

It is no fault in Python. A tenth cannot be written exactly in binary, just as a third cannot in decimal. Two habits follow: never compare floats with `==`, and count money in **cents**, as integers.

## Cutting strings

A string is a row of characters with indexes from 0.

!cells D u n g a r v a n | len is 9, the last index is 8.

| Written | Result | Why |
| s[0] | D | first |
| s[-1] | n | last |
| s[3:6] | gar | from 3 up to and not including 6 |
| s[:3] | Dun | from the beginning |
| s[3:] | garvan | up to the end |
| s[::-1] | navragnuD | backwards |

Strings cannot be changed in place: `s[0] = "B"` stops with an error. The methods hand you a *new* string, and you have to keep it. `s.upper()` on a line by itself does nothing that you would ever notice.

## Casting, and what goes wrong

::: What comes out?
? Six short expressions
int("42") is 42
int("4.2") is an error: it is not a whole number
int(float("4.2")) is 4, cut off and not rounded
str(3) + str(4) is "34"
float(7) is 7.0
bool("False") is True, because the text is not empty!
= Read casts from the inside to the outside.
:::

The last one has caused real bugs. If a user types *False*, compare the text: `answer == "True"`.

## Characters are numbers

`ord("a")` is 97, `ord("A")` is 65. So *Zoë* comes before *ann* when Python sorts, and names with a fada come after z, because á has the code 225. For a class list you would sort by a key, such as `sorted(names, key=str.lower)`, and for proper Irish order you need a library.

An emoji has a code as well. A smiley counts as one character in Python (`len` gives 1), though it takes up four bytes in a UTF-8 file.

## Build strings without glue

Instead of many plus signs:

```py
name = "Saoirse"
points = 498.0
print(f"{name} has {points:.0f} points")
---
Saoirse has 498 points
```

The *f* before the quotation mark lets you put variables in curly brackets, and `:.2f` gives two decimals. This is worth learning, for nearly every program you hand in prints something.

## Check yourself

1. s = "LETTERKENNY". What are s[6:9] and s[-3:]?
2. Why is an Eircode not stored as an integer?
3. What is `int("8") * 2`, and what is `"8" * 2`?

*Answers: 1. KEN and NNY. 2. It contains letters, and nobody calculates with it. 3. 16 and "88".*
