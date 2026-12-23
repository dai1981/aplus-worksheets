## Why the bell appears everywhere

Drop a ball into a board full of nails. At each nail it falls to the left or to the right. Very few balls go left every time. Most of them end up somewhere in the middle. If you drop a thousand balls, a bell grows by itself.

Heights, sizes of apples, small errors in measuring: whenever many small, random influences add up, you get this shape. Only two numbers are needed to describe it. The **mean** tells where the middle is. The **standard deviation** tells how wide it is.

Not everything is normal. Incomes are not: a few very rich people pull the curve far to the right. House prices and waiting times are not, either.

## Cut the bell into slices

!bell 100 15 85:115 | A test with the mean 100 and the standard deviation 15. The shaded part, one step to each side, holds about 68 percent.

68, 95, 99.7. These three numbers belong to one, two, and three steps from the middle, **to both sides**. Most questions want only a piece of it. So use the symmetry, and learn the slices.

| Slice, from the middle outward | One side |
| mean to 1 step | 34% |
| 1 to 2 steps | 13.5% |
| 2 to 3 steps | 2.35% |
| beyond 3 steps | 0.15% |

Together that is 50 percent for one half.

::: Add the slices
? μ = 100 and σ = 15. What percentage lies between 85 and 130?
85 is 1 step below: 34 percent.
130 is 2 steps above: 34 + 13.5 = 47.5 percent.
= 81.5 percent
:::

::: Only one tail
? What percentage lies above 115?
Above the middle: 50 percent. From the middle to 115: 34 percent.
= 16 percent
:::

!bell 100 15 115:- | Above 115: 50 − 34 = 16 percent.

Make a small sketch and shade what the question asks for. "Above", "below", and "between" are mixed up in the head, but not on paper.

## z: how many steps?

What if the number does not lie exactly on a step? Then you calculate how many steps it is away from the middle.

z = {x − μ//σ}

::: A step and a half
? μ = 64 and σ = 8. Find z for 76 and for 58.
(76 − 64) ÷ 8 = 1.5.
(58 − 64) ÷ 8 = −0.75.
= 1.5 and −0.75
:::

Plus means above the average, and minus means below. A z between −1 and 1 is quite ordinary. A z of 2.5 is something special, and a z of 6 is probably a typing error.

Backward: x = μ + z × σ. For z = −1.25 it is 64 − 10 = 54.

## Compare apples and oranges

::: Who did better?
? Mia scored 78 on a math test (mean 70, σ = 5). Leo scored 660 on another test (mean 500, σ = 120). Whose result is better, compared with the others?
Mia: 8 ÷ 5 = 1.6.
Leo: 160 ÷ 120, about 1.33.
= Mia
:::

The raw numbers cannot be compared. The z-scores can, because both count in steps. If a **smaller** value is better, as in a race, the more negative z wins.

## From z to a percentage

For steps that are not whole numbers, you need a table or a calculator. A table gives the area to the **left** of z.

| z | Left of it |
| −1.0 | 0.1587 |
| 0.0 | 0.5000 |
| 0.5 | 0.6915 |
| 1.0 | 0.8413 |
| 1.5 | 0.9332 |
| 2.0 | 0.9772 |

Three types of questions come from this one column.

- less than: take the number
- more than: 1 minus the number
- between: the larger one minus the smaller one

::: Between two values
? What part lies between z = −1 and z = 1.5?
0.9332 − 0.1587
= 0.7745, so about 77 percent
:::

If you find more than 0.5 for "more than z = 1", you forgot the "1 minus". A look at the sketch is enough to notice it.

By the way, 0.8413 − 0.1587 = 0.6826. There are the 68 percent again.

## From the percentage to the value

::: Backward
? Heights are normal with a mean of 69 in. and σ = 3 in. How tall are you if you are taller than 84 percent?
84 = 50 + 34, so you are one step above the mean.
= 72 in.
:::

## How many people?

Percentages become numbers if you multiply.

::: Bottles
? A machine fills bottles with a mean of 500 mL and σ = 4 mL. A bottle with less than 492 mL is thrown away. How many out of 6,000 is that?
492 is 2 steps below: 2.5 percent.
0.025 × 6,000
= about 150 bottles
:::

What could the factory do? It could fill in more, say a mean of 504, and then 492 is 3 steps away: 0.15 percent, only 9 bottles. But then it gives away 24 liters of juice. Or it could buy a more exact machine with a smaller σ. Now you see why engineers care more about σ than about the mean.
