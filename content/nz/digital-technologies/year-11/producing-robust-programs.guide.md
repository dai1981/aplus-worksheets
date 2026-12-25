## Somebody will type "seven"

You have tested your ferry booking. It works. On the first evening someone types *seven* for the number of seats, somebody else types *-2* and gets money back, and a third just presses Enter. A program is **robust** when it can cope with all three.

## Four kinds of test data

For *1 to 12 seats*:

| Kind | Examples | What should happen |
| normal | 4, 7 | accepted |
| boundary | 1, 12 | accepted, **just** |
| invalid | 0, 13, −2 | refused, with a hint |
| erroneous | seven, 3.5, nothing | refused, without a crash |

::: Which kind?
? For ages 5 to 17: *17, 18, "abc", 11, 5, −1.*
= Boundary. Invalid. Erroneous. Normal. Boundary. Invalid
? Why are 0 and 13 more valuable than −50 and 900?
= A wrong *<* instead of *<=* shows only right at the edge
:::

The difference between the last two: *invalid* is the right type with a wrong value; *erroneous* is the wrong type.

## Ask until it is right

```py
answers = ["seven", "-2", "", "7"]

def get_seats(low, high):
    while True:
        text = answers.pop(0)
        if not text.isdigit():
            print("Please type a whole number.")
        elif not low <= int(text) <= high:
            print("Between", low, "and", high, "please.")
        else:
            return int(text)

print("Booked:", get_seats(1, 12))
---
Please type a whole number.
Please type a whole number.
Please type a whole number.
Booked: 7
```

(Here a list plays the person. In real life it says *input()*.)

::: Look closely
? Why does "-2" get the first message and not the second?
= *isdigit* refuses the minus. The person did type a whole number, so the message is not fair. Better: try *int(text)* and catch the *ValueError*
:::

A message helps only if it says **what to do now**. "Error 14" helps nobody.

## Checks and what they find

| Check | Question |
| presence | is anything there at all? |
| type | is it a number? |
| range | is it between the limits? |
| length | 7 characters? |
| format | two letters, then four digits? |
| look-up | does it exist in my list? |

::: Valid is not the same as true
? Date of birth: 12.03.1998. All checks pass. She was born in 1989. What helps?
= No check of this kind. Only comparing with a passport. That is **verification**
:::

## A test plan

Write it **before** you test. Otherwise you find what you hoped for.

| Nr | Input | Kind | Expected | What came | OK? |
| 1 | 12 | boundary | booked: 12 | booked: 12 | yes |
| 2 | 13 | invalid | between 1 and 12 | booked: 13 | **no** |
| 3 | 13 | invalid, after the repair | between 1 and 12 | between 1 and 12 | yes |

Line 2 is not a blot on your record. It is the best line in the table, since it proves that you really tested. For the NCEA Level 1 standards, keep evidence like this as you go, with dates or versions. You cannot make it up afterwards.

- **Iterative** testing: after each small piece.
- **Final** testing: everything together, best by somebody else.

## So that somebody can look after it

```py
# poor
def f(a, b):
    return a * 28 + b * 14 if a + b < 10 else (a * 28 + b * 14) * 0.9

# better
ADULT = 28
CHILD = 14
GROUP_SIZE = 10
GROUP_RATE = 0.9

def fare(adults, children):
    total = adults * ADULT + children * CHILD
    if adults + children >= GROUP_SIZE:
        total = total * GROUP_RATE
    return total

print(f(2, 3), fare(2, 3))
print(round(f(6, 4), 2), round(fare(6, 4), 2))
---
98 98
201.6 201.6
```

A good comment says **why** and not what. *# add 1 to i* is noise. *# groups of ten get 10% off since May* is worth something.

## People make mistakes, so plan for it

Two things from the world of design often get mixed up. **Prevent** the error: a calendar to tap on in place of a date to type. **Help out** of the error: "This day is full. The 14th still has room." Good programs do both. A third one is the way back: an *undo*, or a question before something is deleted.

::: Which of the two?
? *The button stays grey until everything is filled in.* / *"No such street. Did you mean Moa Road?"*
= Preventing. Helping out of it
:::

## At home

Give your program to two people who have never seen it, the youngest and the oldest you can find. Say nothing. Write down where they stop. Every "Oh, you have to …" on the tip of your tongue is a bug.

## Try it yourself

1. Write *get_time()* for times such as 18:45. List at least nine tests first.
2. Repair *get_seats* so that −2 gets a fair message.
3. Exchange programs with a friend. Whoever makes the other one's crash first wins.
