## The train that goes both ways

The coaches of a train carry numbers so that nobody has to run along the platform. The letters of a word in Python have numbers too, and even two sets of them: from the engine and from the guard’s van.

!cells K A V E R I | From the front the places are 0 1 2 3 4 5, from the back −6 −5 −4 −3 −2 −1

```py
name = "KAVERI"
print(name[0], name[5], name[-1])
print(name[1:4])
print(name[:3], name[3:])
print(len(name))
---
K I I
AVE
KAV ERI
6
```

A piece such as `name[1:4]` is called a **slice**. Imagine the cuts *between* the letters: cut 1 lies after the K, cut 4 after the E. What lies between them is AVE. So the letter at place 4 does not belong to it, and the length is 4 − 1 = 3.

::: Cut the word
? `w = "PLATFORM"`. What are `w[4:8]` and `w[5]`?
P0 L1 A2 T3 F4 O5 R6 M7.
From place 4 up to the end, 8 being outside.
= FORM and O
:::

Beyond the end a slice is patient: `w[4:100]` gives FORM as well. A single index is not: `w[100]` is an IndexError.

`name[::-1]` runs backwards through all of it: IREVAK. With this a **palindrome** is tested in one line, `w == w[::-1]`. MALAYALAM passes the test.

## Strings cannot be repaired, only replaced

```py
city = "bombay"
new = city.replace("bombay", "mumbai")
print(city)
print(new.capitalize())
---
bombay
Mumbai
```

`replace` gave a new string and left the old one alone. Strings are **immutable**. `city[0] = "B"` leads to a TypeError. Whoever writes `city.upper()` on a line by itself and wonders why nothing happened has forgotten to store the result.

## Text or number?

| Written | Type | `* 2` gives |
| 7 | int | 14 |
| 7.0 | float | 14.0 |
| "7" | str | "77" |
| True | bool | 2 |

The last row is odd but true: Python counts True as 1. You need not use it, but you should not be surprised.

::: Plus has two trades
? What do `"12" + "5"`, `12 + 5` and `"12" + 5` give?
Between two texts, plus joins.
Between two numbers, plus adds.
Between text and number it does not know what is meant.
= "125", 17 and a TypeError
:::

## Changing the type

`int("48")` makes the number 48. `str(48)` makes a text. `float("4.8")` gives 4.8. Two things are worth remembering:

- `int(4.9)` is 4. It cuts, it does not round. For rounding there is `round(4.9)`.
- `int("4.8")` and `int("ten")` stop with a ValueError. `int()` reads only whole numbers written in digits.

What type should the data have? A mobile number, an Aadhaar number or the number of a bus such as 12A is text. You never add two of them. And a leading 0 survives only in text.

## Small letters, large letters, codes

In ASCII, A is 65 and a is 97. That is why `"Z" < "a"` is True: 90 is less than 97. In a sorted list all the words with capitals come first.

```py
print(ord("D"), chr(100))
print("Delhi" == "delhi")
print("Delhi".lower() == "delhi")
---
68 d
False
True
```

If a program is to accept Yes, YES and yes, change the input to small letters once and compare once.

## Three errors, three times of day

| Error | When does it show up? | Example |
| syntax error | before the start | `print("Hi"` |
| runtime error | in the middle | `names[10]` in a list of 3 |
| logic error | never by itself | average = a + b / 2 |

::: Name the error
? `print("Age: " + 15)`. Which of the three is it?
The brackets and quotes are in order, so Python begins to run.
Then it is asked to join text and number.
= a runtime error, namely a TypeError; with str(15) it works
:::

## Building sentences

An **f-string** has an f before the quote. What stands in braces is worked out.

```py
stop = "Majestic"
mins = 7
print(f"{stop} in {mins} min")
print(f"then in {mins + 4} min")
---
Majestic in 7 min
then in 11 min
```

It saves plus signs, `str()` and forgotten spaces. For a price write `{p:.2f}`, and 45.5 becomes 45.50.

## Letters in Indian scripts

`len("नमस्ते")` is 6 although you see fewer signs. In Unicode a vowel sign and the virama are characters of their own, which join with the letter before them. So Python counts what is stored and not what the eye sees. If you write programs for your own language, you should know this.

## Vanity plate

This page is an advance on Class XI, for the Class X paper in Computer Applications contains no Python. Write a program that takes your first name and your village and builds a user name from the first three letters of one and the last three of the other, all in small letters, followed by the length of both. Try it with ten people of your class. What happens with a name of two letters? If nothing breaks, you may thank the patience of slices.
