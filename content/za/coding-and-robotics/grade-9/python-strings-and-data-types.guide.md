## A word is a row of letters

```py
word = "MZANSI"
print(word[0], word[5], len(word))
---
M I 6
```

| M | Z | A | N | S | I |
| 0 | 1 | 2 | 3 | 4 | 5 |

Six letters, numbers 0 to 5. So the last one is always *length minus 1*, or simply `[-1]`.

## A slice of it

`word[1:4]` means: from number 1 **up to but not including** 4. Think of the numbers as standing *between* the letters, like cuts of a knife. Then 1 to 4 is exactly three letters.

::: Cut it
? "MZANSI"[1:4]
1 is Z, 2 is A, 3 is N
= ZAN
:::

::: How long?
? How many letters does `word[2:9]` have in a word that is long enough?
9 − 2
= 7
:::

Shortcuts: `word[:2]` from the beginning, `word[4:]` to the end.

## The four types

| Type | Example | For |
| int | 12 | counting |
| float | 12.5 | measuring |
| str | "12" | text |
| bool | True | yes or no |

The robot’s name: str. The number of wheels: int. The distance: float. Is the gripper closed? bool.

::: Careful
? What type is a cellphone number?
With an int the 0 in front would be lost, and nobody adds up phone numbers.
= str
:::

## Changing the type

```py
print(int("7") + 3)
print(str(7) + "3")
print(int(9.8))
---
10
73
9
```

Three little surprises: `"7"` had to become a number first; a plus between texts *glues*; and `int` cuts off, it does **not** round.

::: Which error?
? `"Age: " + 14`
Text plus number
= TypeError. Write `"Age: " + str(14)` or `print("Age:", 14)`.
:::

## What sensors send

A robot often delivers its readings as a line of text: `"T=23.5;D=48"`. Take it apart:

```py
line = "T=23.5;D=48"
parts = line.split(";")
temp = float(parts[0][2:])
dist = int(parts[1][2:])
print(temp + 1, dist > 40)
---
24.5 True
```

`split` cuts at the semicolon. `[2:]` leaves out the first two signs. Only `float` and `int` turn it into something you can calculate with. This little program is at work in every weather station.

## Taking an ID number to pieces

The first six digits of a South African ID number are the date of birth: year, month, day. (The one here is invented.)

```py
number = "0911245012083"
day = number[4:6]
month = number[2:4]
print(day + "/" + month)
print(len(number) == 13)
---
24/11
True
```

::: Which slice gives the year?
= `number[0:2]`, that is "09"
:::

Now you know why such a number has to be kept secret: anyone who has it knows more about you than you have told them.

## Strings cannot be changed

`word[0] = "K"` does not work: TypeError. You must build a *new* one: `"K" + word[1:]`. A list may be changed, a string may not. Imagine beads on a string that has been glued.

::: Build a new word
? Out of "ROBOT" make "ROBOTS" and then "BOTS".
= `w = "ROBOT" + "S"`, then `w[2:]`
:::

## The name machine

Write a program that asks for a first name and surname and makes a **user name** out of them: the first three letters of the surname, the first of the name, and the length of both names together, all in small letters (`.lower()`). *Lindiwe Khumalo* becomes *khul14*. Try it with the names of your whole class. Are there two the same? What happens with a surname such as *Li*, with *Van der Merwe*, with *Mc-Kay*? Repair the program until nobody in your class is left out. Names are not all alike, and good software knows that.
