## What happens at a call?

Python puts a bookmark at the place of the call, jumps into the function, does the work, and comes back to the bookmark **with a value**.

```py
def triple(n):
    return n * 3

print(triple(4) + triple(triple(1)))
---
21
```

::: Replace instead of guessing
? Write the value in place of each call, from the inside out.
triple(1) → 3, triple(3) → 9, triple(4) → 12
12 + 9
= 21
:::

This way of working always leads to the goal, however wild it looks.

::: A longer one
? `process(n)` returns `n * 4 + 6`. What is process(process(1))?
Inside: 1 × 4 + 6 = 10
Outside: 10 × 4 + 6 = 46
= 46
:::

## Function or procedure?

- A **function** *answers*: it returns a value. *How large is the area?*
- A **procedure** *acts*: it draws, saves, prints. *Draw the board!*

In Python both are made with *def*. The difference: without *return* you get **None**.

```py
def cheer(name):
    print("Go,", name)

x = cheer("Ava")
print(x)
---
Go, Ava
None
```

If None suddenly appears in your output, then you have almost certainly forgotten a *return*, or printed a procedure.

## Who can see which variable?

```py
score = 10

def bonus():
    score = 99
    print("inside", score)

bonus()
print("outside", score)
---
inside 99
outside 10
```

Inside, a **local** *score* was made. The **global** one outside has not been touched. If a function should change something outside, let it *return* the new value:

```py
def add_bonus(score):
    return score + 5

score = add_bonus(10)
print(score)
---
15
```

::: Why not simply use global variables everywhere?
? A program has 2,000 lines, and suddenly *score* is wrong. What do you have to search?
With global variables: every line, for each one could have changed it.
= With parameters and return: only the functions that get *score*. That is why good programs hardly have any global variables.
:::

## Default values and several results

```py
def greet(name, times=1):
    return ("Hi " + name + "! ") * times

print(greet("Kim"))
print(greet("Kim", 2))

def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 9, 2])
print(low, high)
---
Hi Kim! 
Hi Kim! Hi Kim! 
2 9
```

## Random numbers

```py norun
import random
random.randint(1, 6)       # 1 to 6, both
random.choice(["A", "B"])  # one of them
random.random()            # 0 up to 1
```

**Attention:** *randint* includes the last number, *range* does not. This has cost many people points.

::: How many values?
? n = random.randint(3, 15). How many different ones, and how likely is a 7?
15 − 3 + 1
= 13 values, each with {1/13}
:::

::: Even numbers only
? How do you get a random even number from 2 to 20?
There are 10: 2 × 1 to 2 × 10.
= `2 * random.randint(1, 10)`
:::

### Two dice are not one large die

*randint(2, 12)* is not the same as *randint(1, 6) + randint(1, 6)*. Count the ways:

!cells sum: 2 3 4 5 6 7! 8 9 10 11 12 / ways: 1 2 3 4 5 6! 5 4 3 2 1 noidx | In how many ways can you throw each sum with two dice?

The 7 comes up in 6 of the 36 cases, the 2 only in one. With *randint(2, 12)* all eleven would be equally likely, and your board game would be wrong.

### Simulate it

You do not know the formula? Then let the computer throw 100,000 times. (Such a method is called *Monte Carlo*.)

```py norun
hits = 0
for i in range(100000):
    d = random.randint(1, 6)
    e = random.randint(1, 6)
    if d + e == 7:
        hits += 1
print(hits / 100000)       # about 0.167
```

6 ÷ 36 = 0.1666… The more tries, the closer it gets.

## Is it really random?

Computers cannot throw dice. They calculate a long list of numbers that *looks* random: **pseudorandom**. Whoever knows the start value (the *seed*) can predict them all.

- *An advantage:* with `random.seed(7)` you get the same numbers each time: ideal for hunting a bug.
- *A danger:* never make passwords with *random*. For that there is the module *secrets*.

## Test a function with chance in it

How can you test something that is different each time? Test what must **always** hold: is each number from 1 to 6? Did all six come up in 1,000 throws? Is the average near 3.5?

**Your project:** *Pig*, a dice game. Throw as often as you like and collect the points. But with a 1 all points of this round are gone. Write the functions *throw()*, *play_round(limit)*, and *simulate(limit, n)*. With which limit do you get the most points on average? Let your program find out! *(It should be around 20.)*
