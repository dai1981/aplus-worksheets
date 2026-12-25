## The tide as one equation

In a harbour the depth of water goes up and down between 1 m and 5 m, about twice a day. Can one plain cosine curve describe it? Not as it stands. y = cos x only runs between −1 and 1, and one wave takes 360°. We have to lift it, stretch it and squash it.

Let us say a full tide takes 12 hours. (In fact it is nearer to 12 hours 25 minutes.) With t in hours after high water:

h = 3 + 2cos(30t)

| Part | What it does |
| 3 + | lifts the whole curve, so that the middle is at 3 m |
| 2 × | makes the wave twice as tall: from 1 m to 5 m |
| 30t | runs through 360° in 12 hours instead of 360 |

!fn 0 12 0 6 1 1 3+2*cos(pi*x/6) ~0*x+4 | Depth in metres over 12 hours. The line at 4 m is what a certain boat needs

::: When can the boat come in?
? A boat needs 4 m of water. For which times in the 12 hours after high water is there enough?
3 + 2cos(30t) = 4, so cos(30t) = 0.5
30t = 60° or 300°
t = 2 or t = 10
= From 0 to 2 hours and from 10 to 12 hours
:::

At Leaving Certificate Higher Level these are the functions a + b sin cθ and a + b cos cθ. You are expected to read off the **range** and the **period**: here [1, 5] and 12.

## Outside and inside

Every transformation is one of two kinds, and it depends on where you change the formula.

| Change | Where | Effect on y = f(x) |
| f(x) + 3 | outside | up 3 |
| 2f(x) | outside | twice as far from the x-axis |
| −f(x) | outside | flipped in the x-axis |
| f(x + 3) | inside | **left** 3 |
| f(2x) | inside | squeezed to **half** the width |
| f(−x) | inside | flipped in the y-axis |

What is done outside happens to the heights, and it does what it says. What is done inside happens to x, and it does the opposite of what you expect.

## Why “the opposite”?

Suppose a film begins at 8 o’clock. My clock is 3 hours fast. I set off when my clock says 8, but the real time is only 5. I am sitting there three hours too soon.

In the same way f(x + 3) looks three steps **ahead**. Whatever f does at 0, the new function already does at x = −3. So everything arrives earlier, further to the left.

With f(2x) you run through the film at double speed, and it is over in half the time.

::: Follow one point
? The point (6, 4) lies on y = f(x). Which point must lie on y = f(2x) − 1?
Inside: 2x must be 6, so x = 3
Outside: 4 − 1 = 3
= (3, 3)
:::

Moving **one point** is a safer check than remembering rules. Take the turning point or a place where the curve cuts an axis.

## Several at once

::: From words to a formula
? The graph of y = x^2 is flipped in the x-axis, then moved 2 to the right and 5 up. What is its equation?
Flip: −x^2
Right 2: −(x − 2)^2
Up 5: −(x − 2)^2 + 5
= y = 5 − (x − 2)^2
:::

The order can matter. If you go up 5 first and flip afterwards, you get a curve that has moved down 5. The rule that works: write the function step by step, in the order you do it, and put brackets round what you already have.

## What stays the same

After a translation the shape is the same, and so is its size: congruent. After a stretch it is not. A parabola made twice as steep is no longer the same shape at the same scale.

Some points do not move at all. When you form 2f(x), the points on the x-axis stay where they are, because twice nothing is nothing. The roots do not change. When you form f(x) + 3, they do.

## A habit for graph questions

!flow Choose a point you know ; Undo the inside change ; Do the outside change ; Test it in the formula

## Check yourself

1. What are the range and the period of y = 1 + 4sin(3θ), with θ in degrees?
2. f(x) = x^3. Describe how to get y = (x + 1)^3 − 2.
3. The graph of f has roots 2 and 8. What are the roots of f(2x)? And of f(x − 1)?

*Answers: 1. [−3, 5] and 120°. 2. One left and two down. 3. 1 and 4; 3 and 9.*
