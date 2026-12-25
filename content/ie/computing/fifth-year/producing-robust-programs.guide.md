## The user who types “twelve”

You have finished. It works. You give it to your brother, and in ten seconds it has crashed. He typed *twelve*, or pressed Enter without typing at all. He is not stupid. He is a user, and users do what you did not think of. A program that can cope with that is called **robust**.

## Build the wall first

**Defensive design** means expecting trouble. For every input ask: what is allowed, and what happens with the rest?

| Check | Question | Example |
| presence | is there anything at all? | name is not empty |
| type | is it a number? | text.isdigit() |
| range | between which limits? | 0 to 625 points |
| length | how many characters? | password has at least 12 |
| format | what pattern? | dd/mm/yyyy |

```py
def read_points(text):
  if text == "":
    return "nothing typed"
  if not text.isdigit():
    return "digits only, please"
  points = int(text)
  if points > 625:
    return "625 is the maximum"
  return points

for t in ["", "abc", "626", "625", "0", "-5"]:
  print(repr(t), "->", read_points(t))
---
'' -> nothing typed
'abc' -> digits only, please
'626' -> 625 is the maximum
'625' -> 625
'0' -> 0
'-5' -> digits only, please
```

The order of the checks counts. If `int(text)` came first, *abc* would crash the program before any check was reached.

A good message says **what is wrong and what to do**. “Error 17” helps nobody.

Another way is to try it and to catch the failure:

```text
try:
    age = int(input("Age: "))
except ValueError:
    print("Please type a whole number.")
```

## Four kinds of test data

A program accepts ages from 12 to 18.

| Kind | Example | Expected |
| normal | 15 | accepted |
| boundary | 12 and 18, also 11 and 19 | accepted, refused |
| invalid | 40 | refused: wrong range |
| erroneous | “fifteen” | refused: wrong type |

Most mistakes sit on the **boundary**, because `>` and `>=` differ in just one value. If you may make only two tests, make them there.

Write the **expected** result down *before* you run it. Otherwise you look at the output and say: “Yes, that looks fine.” That is hoping, not testing.

## Unit, function, system

The Leaving Certificate looks at tests from another side too: how much of the program is tested at once?

::: A booking program for a sports hall
? Three levels
**Unit test:** one small piece. Does `is_free(hall, hour)` give False for a booked hour?
**Function test:** one complete ability. Can a member make a booking and see it in the list?
**System test:** everything together, like in real life. Twenty members on Monday at seven, with old phones.
= From small to large. An error found in the unit test takes minutes to repair, one found by the users takes days.
:::

A unit test can be a line of code:

```py
def is_free(booked, hour):
  return hour not in booked

assert is_free([17, 18], 19) == True
assert is_free([17, 18], 17) == False
assert is_free([], 8) == True
print("all tests passed")
---
all tests passed
```

`assert` is silent as long as the statement is true, and stops loudly if it is not. Keep these lines and run them after every change. Then you notice at once if you break something that used to work.

## Three kinds of error

- **Syntax:** the grammar is wrong. Nothing runs, and Python shows you the line, or the line *after* the mistake.
- **Run-time:** it starts and falls over, for example when dividing by zero.
- **Logic:** it runs and lies. These you find only with tests and with a trace.

## Easy to maintain

In half a year you yourself will be a stranger to your code. So:

- names that speak: `free_seats`, not `x2`
- short functions with one job
- constants at the top instead of a bare 625 in seven places
- comments that say **why**. `# add 1` beside `n = n + 1` is noise. `# the hall is closed on bank holidays` is help.

## For your project

In the coursework you hand in a report as well as the program. Do not write only “I tested it and it works”. A table with *input, expected, actual, what I changed* shows that you worked properly, and the tests that **failed** are the most interesting rows.

## Check yourself

1. A month is a number from 1 to 12. Name two boundary values that must be refused.
2. Which kind of check finds that somebody has typed 31/02/2027?
3. A program for the average divides by the number of marks. Which test must not be missing?

*Answers: 1. 0 and 13. 2. Neither a format check nor a simple range check: the form is right, but the day does not exist. You have to compare the day with the month. 3. The empty list, since then it would divide by zero.*
