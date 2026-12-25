## Two water tanks

At 6 in the morning one tank on the roof holds 40 litres, and the pump adds 15 litres every minute. The neighbour’s tank holds 200 litres and loses 5 litres a minute through a leak. You can say how much is in each tank at any minute, without looking. The two stories have the same shape:

**start + change × number of steps**

| Minute x | Tank 1 | Tank 2 |
| 0 | 40 | 200 |
| 1 | 55 | 195 |
| 2 | 70 | 190 |
| 3 | 85 | 185 |

Tank 1 follows 15x + 40. Tank 2 follows −5x + 200. Both are linear polynomials: x appears, but no x^2 and no x^3.

## How to spot a linear pattern

Take the values for x = 0, 1, 2, 3 and write the differences below them. If the differences are all equal, the rule is linear.

- 40, 55, 70, 85: differences 15, 15, 15. Linear.
- 1, 4, 9, 16: differences 3, 5, 7. Not linear, these are squares.
- 3, 6, 12, 24: differences 3, 6, 12. Not linear, it doubles.

Watch the x-values. If they jump by 2, an equal difference still means linear, but the change **per step** is half of it.

## Build the rule from a pattern

::: Matchstick huts
? Figures 1, 2, 3 need 6, 11, 16 sticks. How many does figure x need?
The difference is 5, so the rule begins with 5x
Figure 1: 5 × 1 = 5, but we need 6, so add 1
= 5x + 1
:::

Test it on a figure you did not use: 5 × 3 + 1 = 16. Correct. The 1 is the stick you would have at "figure 0": the first wall, before any hut is finished.

## What a and b look like on a graph

!fn 0 8 0 200 1 40 15*x+40 200-5*x | Green: the filling tank. Orange: the leaking tank. They meet at 8 minutes, at 160 litres.

In y = ax + b

- **b** is where the line cuts the y-axis. It is the value before anything has happened.
- **a** is the slope: how much y changes when x goes up by 1. If a is negative, the line falls.

Both lines meet when 15x + 40 = 200 − 5x. Then 20x = 160 and x = 8. The graph and the equation tell the same story.

::: Slope from two points
? A line passes through (1, −11) and (2, −18)
x goes up by 1
y goes from −11 to −18, a change of −7
= The slope is −7
:::

If x goes up by 3 and y by 12, the slope is 12 ÷ 3 = 4. Always divide the change in y by the change in x, never the other way.

## Growth or decay?

Look only at the sign in front of x. y = 5 − 2x begins with a friendly 5, but it loses 2 at each step, so it is decay. Write it as −2x + 5 if the order confuses you.

A useful question for decay: when does it reach zero? The leaking tank is empty when 200 − 5x = 0, so x = 40. After 40 minutes the rule stops making sense, because a tank cannot hold −5 litres. Every rule from real life has such limits.

## Words you need

- **Degree:** the highest power of x. In 2x^8 + 7 + 7x^9 it is 9, wherever the term stands.
- **Coefficient:** the number in front. In x − 3 the coefficient of x is 1.
- **Constant term:** the part without x. In 4x it is 0.

::: Find the rule from two facts
? A phone plan costs ₹220 for 10 GB and ₹280 for 16 GB, with equal steps
6 GB more cost ₹60 more, so 1 GB costs ₹10
10 GB cost ₹100, so ₹120 is fixed
= y = 10x + 120
:::

Check with the second fact: 10 × 16 + 120 = 280.

## Typical slips

- 40x + 15 for "₹40 to start and ₹15 a kilometre". Ask: what do I pay if I do not move at all?
- Adding first: (15 + 40) × 8. The start is paid only once.
- Reading the slope from the first y-value.

## Try this at home

Ask for an electricity or mobile bill. Find the fixed charge and the rate, and write y = ax + b for it. Then guess next month’s bill for twice the units. It will not be twice the bill. Can your family explain why?
