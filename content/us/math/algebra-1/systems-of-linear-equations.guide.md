## What a solution really is

x + y = 10 has endless solutions: 1 and 9, 4 and 6, 2.5 and 7.5. The equation x − y = 4 also has endless solutions. A system asks for the one pair that is on **both** lists.

| x | y for x + y = 10 | y for x − y = 4 |
| 5 | 5 | 1 |
| 6 | 4 | 2 |
| 7 | 3 | 3 |
| 8 | 2 | 4 |

At x = 7 the lists agree. So the solution is (7, 3), and a graph shows the same thing.

!fn 0 10 -2 10 1 2 10-x x-4 ^S,7,3 | Each line is a list of pairs. The crossing point is on both lists.

A table like this is slow, but it shows what the shortcuts below are good for: they jump straight to the row where both agree.

## Choose the method before you start

Look at the letters for three seconds. It saves minutes.

- One letter already stands alone, such as y = 3x − 1? Use **substitution**.
- The same letter has the same or the opposite number, such as 4y and −4y? Use **elimination** right away.
- One number is a multiple of the other, such as 2x and 6x? Multiply **one** equation.
- Nothing fits, such as 3x and 5x? Multiply **both** equations.

::: Substitution, with parentheses
? y = 3x − 1 and 2x − y = −3
Put 3x − 1 in the place of y, with parentheses: 2x − (3x − 1) = −3.
2x − 3x + 1 = −3, so −x = −4 and x = 4.
Back into the short equation: y = 3 × 4 − 1 = 11.
= (4, 11)
:::

Without the parentheses you would write 2x − 3x − 1, and the answer would be wrong. This is the number one mistake with substitution.

::: Multiply both
? 3x + 2y = 4 and 5x − 3y = 13
Goal: 6y and −6y. First equation times 3: 9x + 6y = 12.
Second equation times 2: 10x − 6y = 26.
Add them: 19x = 38, so x = 2.
Back in the first: 6 + 2y = 4, so 2y = −2.
= (2, −1)
:::

You could make the x-terms equal instead, but then both have the same sign and you must subtract. Opposite signs and adding are safer. If you have a free choice, choose the letter with opposite signs.

## Why are you allowed to add equations?

If two bags weigh the same, and two boxes weigh the same, then bag plus box weighs the same on both sides. An equation says that its two sides are equal, so you add equal things to equal things. Nothing magical happens. But it only works if you add **everything**: the x-terms, the y-terms, and the numbers on the right.

## When both letters disappear

| You get | The lines are | Number of solutions |
| x = 3 | crossing | exactly one |
| 0 = 5 | parallel | none |<!--wrong-->
| 0 = 0 | the same line twice | endless |

::: Before you calculate
? 2x − 6y = 10 and −x + 3y = −5
The second equation times −2 is 2x − 6y = 10.
That is the first equation again.
= The same line: every point on it is a solution.
:::

If the second equation were −x + 3y = 4, then times −2 would give 2x − 6y = −8. The same left side cannot be 10 and −8, so there would be no solution.

## Word problems: count, then value

Many stories have the same skeleton. One equation counts things. The other adds their value.

::: Coins
? A jar has 34 coins, only dimes and quarters. Together they are worth $5.50. How many quarters are there?
Count: d + q = 34.
Value in cents: 10d + 25q = 550.
First equation times 10: 10d + 10q = 340. Subtract it: 15q = 210.
= 14 quarters (and 20 dimes)
:::

Check the value: 20 × 10 + 14 × 25 = 550. Work in cents, and the decimals never appear.

::: With and against the wind
? A drone flies 24 miles in 2 hours with the wind and needs 3 hours for the way back. How fast is the wind?
With the wind: 24 ÷ 2 = 12 mph, so d + w = 12.
Against it: 24 ÷ 3 = 8 mph, so d − w = 8.
Add: 2d = 20, so d = 10.
= The wind blows at 2 mph.
:::

Two habits help here. Choose letters that remind you of the thing, d for dimes, not x. And at the end, read the question again: it may ask for only one of the two numbers, or for their sum.

## The test that never lies

Put your pair into **both** original equations. A wrong pair often fits one of them by accident, because you used that equation to find the second letter. It almost never fits both.
