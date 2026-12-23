## A line cuts the plane in two

The line y = x + 1 is a border. On one side of it are all the points with y > x + 1, and on the other side all the points with y < x + 1. An inequality chooses **one side**. A system of two inequalities chooses the points that are on the correct side of both borders.

!fn -6 6 -6 6 2 2 x+1 ~-2*x+4 >x+1 <-2*x+4 P,-3,1 | The solutions of y ≥ x + 1 and y < −2x + 4 are where both colors lie on top of each other. P is one of them.

Point P is (−3, 1). First inequality: 1 ≥ −2, true. Second: 1 < 10, true. It belongs to the region. Try (2, 0) as well: 0 ≥ 3 is false, so you can stop right there. One "no" is enough.

## Draw one border at a time

1. Pretend the sign is "=" and draw the line.
2. Solid or dashed? The extra line under ≤ and ≥ means that the border belongs to the solution. No extra line, no solid border.
3. Test (0, 0). True: shade the side with the origin. False: shade the other side.

If the border goes through the origin, take another easy point, such as (0, 5) or (5, 0).

::: Test instead of guessing
? Shade 3x − 2y > 6.
Border: 3x − 2y = 6 goes through (2, 0) and (0, −3). Dashed.
Test (0, 0): 0 > 6 is false.<!--wrong-->
= Shade the side without the origin, below the line.
:::

Look closely. The sign is ">", but you shade **below**. The rule "greater means above" only works when y stands alone on the left. Here you would have to divide by −2 first, and that flips the sign: y < 1.5x − 3. The test point does not care about any of this. It is always right.

## Upright and level borders

| Inequality | Border | Shade |
| x > 3 | upright line at 3 | to the right |
| x ≤ −1 | upright line at −1 | to the left |
| y ≥ 2 | level line at height 2 | above |
| y < 0 | the x-axis | below |

In stories, x ≥ 0 and y ≥ 0 are often not written down, but they are true: nobody works −3 hours. Together they keep only the upper right quarter.

## Corners and borders

What about the point where the two borders cross? It is a solution only if **both** borders are solid. If one of them is dashed, the corner is out, because it fails that inequality.

::: Exactly on the border
? Is (1, 2) a solution of y ≥ x + 1 and y < −2x + 4?
First: 2 ≥ 2 is true.
Second: 2 < 2 is false.<!--wrong-->
= No
:::

This is a favorite test question. "It lies on the line" is not an answer yet. You must ask which kind of line.

And sometimes there is no overlap at all. y > x + 3 and y < x − 1 have parallel borders, and the shaded sides point away from each other. This system has no solution. If you swap the signs, the solution is the whole strip between the two lines.

## Reading a graph backward

A graph is given and you must find the system. Collect the facts for each border separately.

- Where does it cross the y-axis? That is b.
- How does it climb? That is m.
- Solid or dashed? That decides about the "or equal to".
- Is the overlap above or below this border? That decides the direction.

Work through all four for the first line and cross out the answer choices that do not fit. Usually only one or two are left before you even look at the second line.

## From a story to a region

::: Baking for a sale
? You bake x trays of cookies and y cakes. A tray takes 1 hour, a cake takes 2 hours, and you have at most 10 hours. You need at least 6 things to sell. Write the system.
Time: x + 2y ≤ 10.
Number of things: x + y ≥ 6.
Nothing can be negative: x ≥ 0 and y ≥ 0.
= x + 2y ≤ 10, x + y ≥ 6, x ≥ 0, y ≥ 0
:::

!fn 0 11 0 7 1 1 5-0.5*x 6-x A,4,3 B,8,1 .C,2,3 | Under the time border and above the number border: A and B are possible, C is not.

Every whole-number point in the region is a real plan.

| Point | Hours used | Things to sell | Possible? |
| A (4, 3) | 10 | 7 | yes, with no time left |
| B (8, 1) | 10 | 9 | yes |
| C (2, 3) | 8 | 5 | no, one thing is missing |

So a system of inequalities does not give you *the* answer. It gives you a map of everything that is allowed. Choosing the best point on that map, for example the one with the most money, is what planners in factories and airlines do all day.
