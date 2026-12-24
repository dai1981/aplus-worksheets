## The melon drop

At the Chinchilla Melon Festival in Queensland people ski on watermelons. Suppose you'd like to program a small game about it: with each push you slide between 1 and 6 metres, by chance. The track's 20 metres long. If you write that in one long piece, you'll get lost. So: small parts with names.

```py
import random

def push():
    return random.randint(1, 6)

def ride(length):
    pos = 0
    pushes = 0
    while pos < length:
        pos = pos + push()
        pushes += 1
    return pushes

random.seed(3)
n = ride(20)
print(n >= 4 and n <= 20)
---
True
```

::: Why between 4 and 20 pushes?
Best case: always 6. 6 + 6 + 6 = 18, that's not enough yet. Worst case: always 1
= at least 4, at most 20
:::

With *random.seed(3)* the "chance" is the same each time. For testing that's worth gold; for the game you leave it out.

## Both ends count

*random.randint(1, 6)* gives 1, 2, 3, 4, 5 **or 6**. Careful, *range(1, 6)* stops at 5: the same numbers, a different rule.

::: What do you write?
? a) coin b) year from 1901 to 2000 c) a random name from the list *team* d) an even number from 2 to 20
= a) *randint(0, 1)* b) *randint(1901, 2000)* c) *random.choice(team)* or *team[randint(0, len(team) − 1)]* d) *randint(1, 10) * 2*
:::

::: Are two dice the same as *randint(2, 12)*?
= No! With two dice 7 comes up six times as often as 2. With *randint(2, 12)* all are equally likely
:::

## With an answer or without

```py
def area(w, h):          # function: gives something back
    return w * h

def line(n):             # procedure: just does something
    print("-" * n)

line(10)
print(area(3, 4) + area(2, 5))
---
----------
22
```

::: What does *print(line(5))* show?
= five dashes, and then *None*: there was nothing to give back
:::

## What a function doesn't know

```py
score = 10

def bonus(s):
    s = s + 5
    return s

bonus(score)
print(score)
score = bonus(score)
print(score)
---
10
15
```

::: Why's the first one still 10?
= *s* is a **local** copy. The result was given back, but nobody caught it
:::

**Global** variables that everyone changes are tempting and a nuisance: when something's wrong, any of 20 functions may have done it. Better: in through the brackets, out through *return*.

## Default values

```py
def shout(word, times=2):
    return (word + "! ") * times

print(shout("Go"))
print(shout("Go", 3))
---
Go! Go! 
Go! Go! Go! 
```

## Test chance

How do you test something that's different every time? You don't check **which** number comes, but whether it's in the range, and whether over 6,000 throws each one comes **about** 1,000 times.

```py
import random
c = [0] * 7
for _ in range(6000):
    c[random.randint(1, 6)] += 1
print(c[0], sum(c), all(850 < x < 1150 for x in c[1:]))
---
0 6000 True
```

## Make it a game

Extend the melon ride to two players who take turns. On metre 7 and metre 13 there's a slippery patch: back 3. Write at least four functions, not one longer than 10 lines, none with a global variable. Then let it play 1,000 times against itself: does the one who starts win more often?
