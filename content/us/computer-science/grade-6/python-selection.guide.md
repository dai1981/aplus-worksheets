## If, elif, else

```py
points = 72
if points >= 90:
    print("gold")
elif points >= 70:
    print("silver")
else:
    print("no medal")
---
silver
```

Three things to notice in the writing:

- a **colon** at the end of the lines with *if, elif, else*
- the lines below are pushed in by **four spaces**. In Python this is not decoration. It says what belongs to the *if*.
- *else* has no condition. It is for "all the rest."

*elif* is short for *else if*.

## Only the first true branch

Take points = 95. Then *points >= 90* is true and also *points >= 70*. Will you see gold **and** silver? No. Python goes down like a mail sorter: the first box that fits gets the letter, and then it is gone.

Therefore the order matters:

```py
points = 95
if points >= 70:
    print("silver")
elif points >= 90:
    print("gold")
---
silver
```

Nobody can ever win gold here! Begin with the **strictest** condition.

::: Three ifs instead
? What if you write *if* three times instead of *if … elif*? points = 95: if points >= 90 print gold; if points >= 70 print silver.
Now these are separate questions. Each one is asked.
= gold and silver are both printed
:::

## = and ==

| Sign | Means | Example |
| = | becomes | age = 12 |
| == | is it equal to? | age == 12 |
| != | is it different from? | age != 12 |
| >= | greater than or equal to | age >= 12 |

*if age = 12:* gives a syntax error. That is good: Python catches this mistake for you.

**> or >=?** "You must be *at least* 13" includes the 13, so >=. "*Over* 13" does not, so >. "*At most* 5" is <=. The words decide.

## and, or, not

```py
temp = 75
rain = False
print(temp > 70 and rain)
print(temp > 70 or rain)
print(temp > 70 and not rain)
---
False
True
True
```

- **and:** strict. Everything must be true.
- **or:** generous. One is enough.
- **not:** turns it around.

::: A range
? A ticket for teenagers is for ages from 13 to 19. Write the condition.
Two borders, and both must hold.
= age >= 13 and age <= 19. With *or* everybody would be a teenager: 80 is >= 13!
:::

::: The classic mistake
? *if color == "red" or "blue":* What is wrong?
Python reads: (color == "red") or ("blue"). A text that is not empty counts as true.
= The condition is *always* true. Write: color == "red" or color == "blue".
:::

## An if inside an if

```py
member = True
total = 40
if member:
    if total >= 50:
        print("free shipping")
    else:
        print("add", 50 - total)
else:
    print("please sign up")
---
add 10
```

Read the *else* by its indentation: it belongs to the *if* that stands exactly above it.

## Put it in order: a trace

```py
x = 9
if x % 3 == 0:
    x = x + 4
if x > 12:
    x = x * 2
print(x)
```

::: What does it print?
? Go line by line.
9 % 3 is 0, so x becomes 13. Now the second question sees 13: 13 > 12 is true, so x becomes 26.
= 26
:::

## Test each road

A program with *if, elif, else* has three roads. One test is not enough! For the medal program: **89, 90, 69, 70** and something small. With 90 you see whether you should have typed >= instead of >.

::: Find the missing case
? if n > 0: print("positive") else: print("negative"). Which number gets a wrong answer?
= 0. It needs an *elif n == 0*.
:::

## Your project: a ticket machine

Under 6: free. From 6 to 17: $8. From 18: $12. On Tuesdays everybody pays $2 less, but nobody gets money back. Write it with *if, elif, else* and one more *if*. Which five customers do you send to test it?
