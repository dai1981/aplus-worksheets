## A pocket calculator that never forgets a promise

In maths, if f(3) = 10 today, then f(3) = 10 tomorrow as well. In ordinary programs that isn’t certain: a function might use a global variable, the time, or a file. **Functional programming** gives the promise back: the same input always gives the same output, and nothing else happens (*no side effects*).

::: Which of these are pure?
? a) `len("cat")` b) `print("hi")` c) `random.randint(1, 6)` d) `x + 1` e) `list.append(4)`
= a and d. b has an effect on the screen, c gives different results, e changes the list
:::

## Two halves of the language, side by side

| | Haskell | Python |
| define | `double x = 2 * x` | `def double(x): return 2 * x` |
| call | `double 4` | `double(4)` |
| anonymous | `\x -> 2 * x` | `lambda x: 2 * x` |
| list | `[3, 1, 4]` | `[3, 1, 4]` |

In Haskell there are no brackets around the arguments, and no `return`: the function *is* its value.

## The type tells the story

`double :: Integer -> Integer`

- **domain**: the set that goes in (Integer)
- **co-domain**: the set out of which the results come (Integer)

::: What do these say?
? a) `isEven :: Integer -> Bool` b) `area :: Float -> Float -> Float`
= a) takes a whole number, gives True or False. b) takes two decimals, gives one
:::

### Partial application

`add x y = x + y`

In truth `add` takes *one* number, and gives back a *function* that is waiting for the second.

::: What is `add 10`?
= A new function that adds 10 to anything: `Integer -> Integer`
:::

```py
def add(x):
    return lambda y: x + y

add10 = add(10)
print(add10(5), add(2)(3))
---
15 5
```

## Three big tools: map, filter, fold

!draw 440 170 ; r 20 20 60 34 L+K 4 ; r 90 20 60 34 L+K 4 ; r 160 20 60 34 L+K 4 ; r 230 20 60 34 L+K 4 ; r 20 72 60 34 Y+K 4 ; r 90 72 60 34 Y+K 4 ; r 160 72 60 34 Y+K 4 ; r 230 72 60 34 Y+K 4 ; r 90 124 60 34 H+K 4 ; r 230 124 60 34 H+K 4 ; t 50 43 "3" 16 ; t 120 43 "8" 16 ; t 190 43 "1" 16 ; t 260 43 "6" 16 ; t 50 95 "9" 16 ; t 120 95 "64" 16 ; t 190 95 "1" 16 ; t 260 95 "36" 16 ; t 120 147 "64" 16 ; t 260 147 "36" 16 ; > 50,56 50,70 K ; > 120,56 120,70 K ; > 190,56 190,70 K ; > 260,56 260,70 K ; > 120,108 120,122 K ; > 260,108 260,122 K ; t 366 68 "map square" 14 ; t 366 120 "filter (> 10)" 14 | And then fold (+) 0: 0 + 64 + 36 = 100

```py
from functools import reduce
nums = [3, 8, 1, 6]
squares = list(map(lambda x: x * x, nums))
big = list(filter(lambda x: x > 10, squares))
total = reduce(lambda acc, x: acc + x, big, 0)
print(squares, big, total)
print(nums)
---
[9, 64, 1, 36] [64, 36] 100
[3, 8, 1, 6]
```

::: What do you notice in the last line?
= *nums* is just as it was. Nothing has been changed, only new lists made: **immutable** data
:::

::: By hand, in Haskell
? a) `map (+3) [1, 5, 9]` b) `filter (<4) [7, 2, 4, 3]` c) `foldl (-) 20 [3, 5]` d) `foldr (-) 20 [3, 5]`
c) (20 − 3) − 5 = 12
d) 3 − (5 − 20) = 18
= a) [4, 8, 12] b) [2, 3] c) 12 d) 18. With minus it makes a difference from which side you fold!
:::

**First-class** means: functions can be put in variables, handed over, given back. A **higher-order** function takes a function or gives one back. *map*, *filter* and *fold* are higher-order.

## Composition

(f ∘ g)(x) = f(g(x)): first g, then f!

::: Work out
? f x = x + 1, g x = 3 × x. a) (f ∘ g) 4 b) (g ∘ f) 4
a) 3 × 4 = 12, 12 + 1 = 13
b) 4 + 1 = 5, 3 × 5 = 15
= 13 and 15. The order counts
:::

## Lists: head, tail, and patience

`[7, 2, 5]` is really `7 : 2 : 5 : []`

| | Result |
| `head [7, 2, 5]` | 7 (an *element*) |
| `tail [7, 2, 5]` | [2, 5] (a *list*) |
| `null []` | True |
| `length [7, 2, 5]` | 3 |
| `4 : [7, 2]` | [4, 7, 2] |
| `[1, 2] ++ [3]` | [1, 2, 3] |

There are no loops, for a counter would have to change. So we take **recursion**:

```text
total [] = 0
total (x:xs) = x + total xs
```

::: Trace `total [7, 2, 5]`
7 + (2 + (5 + 0))
7 + 7 = 14
= 14. Head on the left, tail on the right, empty list as the base case
:::

::: Write `count`: how many items?
= `count [] = 0`, `count (x:xs) = 1 + count xs`
:::

## What is it all good for?

::: Two arguments, one against
= Big data: if no function changes anything, *map* can run on 1,000 servers at once, and it doesn’t matter in which order they finish (MapReduce). Fewer mistakes: you can test a pure function on its own. Against: input, output and saving *are* side effects, so they need special treatment; and it takes getting used to
:::
