## The neighbour’s ladder

You do not buy a ladder for the one time a year when the bulb has to be changed. You borrow it next door. A **module** is such a neighbour: a file with finished functions that somebody has written and thousands have tested. The syllabus of Class XI names three: `math`, `random`, `statistics`.

## Two ways to borrow

```py
import math
print(math.sqrt(144))

from math import ceil, pi
print(ceil(4.1), round(pi, 2))
---
12.0
5 3.14
```

With `import math` you must say each time whose ladder it is: `math.sqrt`. With `from math import ceil` you bring it into your own house and call it simply `ceil`. If you mix them up, a NameError appears.

::: What is wrong?
? `import math` and then `print(sqrt(49))`.
The whole module was imported, not the single name.
Python looks for a function sqrt of your own and finds none.
= write math.sqrt(49), or import with from math import sqrt
:::

`from math import *` fetches everything. It is convenient and dangerous, because a name of your own could be overwritten without notice.

## math: up, down and what type?

| Call | Result | Remark |
| `math.ceil(4.1)` | 5 | up to the next whole number |
| `math.floor(4.9)` | 4 | down |
| `math.floor(-4.1)` | −5 | down means towards minus |
| `math.sqrt(81)` | 9.0 | always a float |
| `math.pow(2, 5)` | 32.0 | always a float |
| `math.fabs(-7)` | 7.0 | float, whereas abs(-7) is 7 |
| `math.sin(math.pi / 2)` | 1.0 | angles in radians |

For degrees: `math.sin(math.radians(30))`. Without the conversion you get the sine of 30 radians, −0.988, and wonder about physics.

::: Tiles for a room
? A floor is 4.3 m long, and one tile is 0.6 m. How many tiles are needed in one row? ceil, floor or round?
4.3 ÷ 0.6 is about 7.17.
Seven tiles leave a gap, so the eighth has to be bought and cut.
= math.ceil(4.3 / 0.6), that is 8
:::

## random: which numbers are possible?

The examination cannot ask which number comes. So it asks which numbers *can* come. That hangs on the ends.

| Call | Smallest | Largest |
| `random.random()` | 0.0 | just below 1 |
| `random.randint(3, 8)` | 3 | **8** |
| `random.randrange(3, 8)` | 3 | **7** |
| `random.randrange(0, 10, 3)` | 0 | 9 (0, 3, 6, 9) |

Remember `randint` as the generous one: it lets both ends in. `randrange` thinks like `range`.

::: A favourite of the board
? `L = [10, 20, 30, 40, 50]`, `a = random.randint(1, 3)`, then `print(L[a])`. Which outputs are possible? What is the largest?
a can be 1, 2 or 3, both ends included.
L[1], L[2], L[3]: never the first and never the last.
= 20, 30 or 40; at most 40
:::

If a loop runs `for i in range(a, 4)`, work it out for the smallest a and the largest a separately, and then look at which of the four given outputs fits one of the cases.

Computer chance is calculated. If you set `random.seed(7)` first, the same “random” numbers come every time. That helps when you are looking for an error.

## statistics: three kinds of middle

```py
import statistics as st
marks = [35, 40, 40, 45, 90]
print(st.mean(marks))
print(st.median(marks))
print(st.mode(marks))
---
50
40
40
```

The **mean** is pulled upwards by the one 90. The **median**, the value in the middle after sorting, does not care. If somebody tells you “the average here is 50”, ask for the median too. With an even number of values the median lies between the two in the middle: `st.median([1, 3, 5, 9])` is 4.0.

**Mode** is the most frequent value, and it works with words as well: `st.mode(["dosa", "poha", "dosa"])` is dosa.

## Built-in needs no import

`len`, `max`, `min`, `sum`, `abs`, `round`, `sorted`, `type` and `input` are always there. `round(7.456, 2)` gives 7.46. A curiosity: `round(2.5)` is 2 and `round(3.5)` is 4, since Python rounds to the even neighbour when it lies exactly in the middle.

::: Built-in or module?
? Which of these need an import: abs, sqrt, len, mean, randint, sum?
abs, len and sum belong to the household.
sqrt lives in math, mean in statistics, randint in random.
= sqrt, mean and randint
:::

## A trap in the file name

Never call your own program `random.py` or `math.py`. Python looks in your folder first, finds your file instead of the module, and the error message is baffling.

## Who does the washing-up?

Write a program for the family. It picks somebody at random each day, but nobody two days running. Let it run for 300 days and count how often each was chosen, then print mean and median of the counts. Is it fair? If your brother doubts it, show him the line with `randint`, or, better still, let him write it himself.
