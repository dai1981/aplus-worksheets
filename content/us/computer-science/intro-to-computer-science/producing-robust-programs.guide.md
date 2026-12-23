## Users do strange things

You ask for the age. You get: 200, −3, "twelve", nothing at all, or a cat walks over the keyboard. A **robust** program does not crash and does not calculate nonsense. It asks again, politely.

Defensive design means: *assume that everything that can go wrong will go wrong.*

## Validation: five checks

| Check | Question | Example |
| **presence** | Is there anything? | name must not be empty |
| **type** | Is it a number? | "twelve" is refused |
| **range** | Is it between … and …? | 0 to 120 |
| **length** | How many characters? | PIN has exactly 4 |
| **format** | Does it follow the pattern? | MM/DD/YYYY, @ in the email |

There is also the **lookup check**: is it in the list of allowed values (AL, AK, AZ …)?

::: Which one catches it?
? (a) "13/45/2026" as a date (b) a password with 3 characters (c) quantity "abc" (d) an empty box
= (a) format is fine (two digits, two digits, four), so it needs a **range** check (b) length (c) type (d) presence
:::

## The loop that does not give up

```py
# input: abc
# input: 200
# input: 16
age = -1
while not 11 <= age <= 18:
    text = input()
    if not text.isdigit():
        print("Please type a number.")
        continue
    age = int(text)
    if not 11 <= age <= 18:
        print("From 11 to 18, please.")
print("Thank you:", age)
---
Please type a number.
From 11 to 18, please.
Thank you: 16
```

**Good error messages** say what was wrong *and* what is right. "Error 5" helps nobody.

::: Validation is not verification
? The user is 16 and types 15. Does validation notice?
15 is possible.
= No. For this there is **verification**: type it twice (passwords!), or show it again: "You are 15. Correct?"
:::

## Test data: four kinds

A field allows ages from **11 to 18**.

| Kind | Example | Expected |
| **normal** | 14 | accepted |
| **boundary** | 11 and 18 | accepted, *just* |
| **invalid** (right type, outside) | 10, 19, 45 | refused |
| **erroneous** (wrong type) | "x", "" | refused |

*Why just at the boundary?* Because there the programmer had to decide between < and <=. If somebody writes `age > 11`, then 14 works and 45 is refused; only the **11** brings it to light.

::: A test plan
? A shop sells 1 to 12 tickets. Give one value of each kind, and also the two that lie just outside.
= normal 5; boundary 1 and 12; just outside 0 and 13; erroneous "five"
:::

A test without an **expected result** is not a test. Write it down *before* you run the program. Otherwise you will believe everything that appears on the screen.

## Three kinds of bugs, three ways to find them

| | When? | How to find it |
| **syntax** | before it starts | read the message and also look at the line *above* it |
| **runtime** | in the middle | which input was it? |
| **logic** | never by itself | trace, compare with the expected result |

::: Name them
? (a) `if x = 5:` (b) `sum(a) / len(a)` with an empty list (c) `perimeter = 2 * width + height`
= (a) syntax (b) runtime: division by zero (c) logic
:::

## Iterative and final testing

- **Iterative:** after each small piece. If something breaks, it must be in the last five lines.
- **Final** (terminal): the whole program at the end, with all parts together, best by *other* people.

Whoever writes 300 lines and tests then for the first time has 300 suspects.

## Rubber duck debugging

Explain your program aloud to a rubber duck on your desk, line by line. "Here I add one to the counter … wait. I do that *before* the comparison!" It sounds silly, and it works, because you have to say what is *there* and not what you mean.

## Maintainable: will you understand it in a year?

```py norun
def f(a, b):
    return a * b * 0.08 + a * b
```

```py norun
SALES_TAX = 0.08

def total_price(price, quantity):
    """Price of an order with tax."""
    net = price * quantity
    return net * (1 + SALES_TAX)
```

Both calculate the same. The second one has good names, a constant, one step per line, and one sentence about what it is for.

::: A useful comment?
? (a) `x = x + 1  # add 1 to x` (b) `x = x + 1  # skip the heading`
= (a) only repeats the code. (b) tells the **why**. Write such ones.
:::

## Who are you, and what may you do?

- **Authentication** checks *who* it is: password, code, fingerprint.
- **Authorization** checks *what* this person may do: read, change, delete.

Limit the number of attempts, never show whether the name *or* the password was wrong, and do not write passwords into the code.

**Break it!** Exchange your program with a partner. Each has five minutes to make the other one's program crash. Write down every trick. The next version must survive them all. (Companies pay real people for this. They are called testers.)
