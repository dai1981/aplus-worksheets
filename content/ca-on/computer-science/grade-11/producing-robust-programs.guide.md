## Somebody will type “twelve”

Your program asks for a number of tickets. You test it with 2 and 4, it works, you hand it in. Then a user types *twelve*, another −3, a third just presses Enter. A **robust** program doesn’t get upset about any of them.

## Four kinds of test data

A form takes the number of tickets, **1 to 8**.

| Kind | Example | Expected |
| normal | 3, 6 | accepted |
| boundary | 1 and 8 | accepted |
| invalid (right type, wrong range) | 0, 9, −3 | “1 to 8, please” |
| erroneous (wrong type) | twelve, nothing | “Digits only, please” |

Boundary data finds the most bugs, because < and <= look so alike. Write down the expected result **before** you run the test. Otherwise it’s too easy to believe whatever the screen says.

## Validate in a loop

```py
# input: twelve
# input: 0
# input: 5
def ask_tickets():
    while True:
        text = input("Tickets (1 to 8): ")
        if not text.isdigit():
            print("Digits only, please.")
        elif not 1 <= int(text) <= 8:
            print("1 to 8, please.")
        else:
            return int(text)

print("Sold:", ask_tickets())
---
Digits only, please.
1 to 8, please.
Sold: 5
```

The order of the tests matters. If you test the range first, int("twelve") crashes before anybody can be polite.

| Check | Question | Example |
| type | Is it the right kind? | digits only |
| range | Is it between the limits? | a month from 1 to 12 |
| length | Is it long enough? | a password of 12 characters or more |
| presence | Is there anything at all? | an empty name |
| format | Does it have the right pattern? | A1A 1A1 |

Validation can’t tell whether an answer is **true**. A birthday of 2009-04-31 can be caught, because April has 30 days. A wrong but possible birthday can’t.

## Three kinds of errors

| Error | When you notice | Example |
| syntax | before the program starts | a missing colon |
| run-time | while it runs, sometimes only on Fridays | dividing by a count that is 0 |
| logic | perhaps never | the average is divided by 10 and there are 12 students |

Logic errors are the dangerous ones: the computer is happy, and the answer is wrong. In 1983 an Air Canada Boeing 767 ran out of fuel in mid-air, partly because the fuel had been worked out with the factor for pounds rather than kilograms. The pilots glided to an old airfield in Gimli, Manitoba, and everybody survived. No machine had complained about the number.

::: Which test would have found it?
? if hours > 12: print("too long"). Exactly 12 hours should also be too long.
Normal data such as 8 or 15: fine
Boundary data, 12: nothing is printed
= Only the boundary test finds the logic error
:::

## Code that a stranger can repair

In ICS3U “maintainable” is a word with marks attached. Compare:

`if a > 7.5 and b == 0: c = d * 1.5`

```py
FULL_DAY = 7.5
hours = 9
rate = 20
overtime = 0
if hours > FULL_DAY:
    overtime = (hours - FULL_DAY) * rate * 1.5
print(overtime)
---
45.0
```

Names, a constant, indentation. Nobody needs a comment to understand it.

## Trade and break

Swap programs with a classmate. You have five minutes to make theirs crash, using only the keyboard. Write a **bug report** for each crash with three lines: what I typed, what I expected, what happened. Then get your own reports back and repair the program. The best tester is the person who didn’t write the code.
