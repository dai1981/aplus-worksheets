## One picture, thousands of graphs

You do not have to learn how y = −2√(x + 3) + 4 looks. You only need to know √x, and four instructions: which way to flip, how much to stretch, how far to move sideways, how far to move up.

g(x) = a × f(x − h) + k

Everything **outside** the function changes the output, so it moves things up and down, just as you would expect. Everything **inside** changes the input, so it moves things left and right, and it always feels backward.

## Why x − 3 goes to the right

Your favorite show starts at 8:00. One day it is moved three hours later. If f tells what is on TV, then at 11:00 you see what used to be on at 8:00. So new(11) = f(11 − 3). To know what is on **now**, you look three hours **back** in the old plan. The plan has moved to the right, and the formula has a minus.

If you do not trust the story, look for the number that makes the inside zero. For √(x + 3), it is −3. There the graph now starts.

| Formula | What happens to every point |
| f(x) + 5 | 5 up |
| f(x − 2) | 2 right |
| f(x + 2) | 2 left |
| 3f(x) | height times 3 |
| {1/3}f(x) | height divided by 3 |
| −f(x) | flipped over the x-axis |
| f(−x) | flipped over the y-axis |
| f(2x) | twice as narrow |

## In which order?

::: Four instructions
? How does g(x) = −2√(x + 3) + 4 come from √x?
Inside: 3 to the left.
Outside, first multiply: stretch by 2, flip over the x-axis.
Then add: 4 up.
= left 3, stretch by 2, flip, up 4
:::

!fn -4 7 -4 5 1 1 -2*sqrt(x+3)+4 ~sqrt(x) -3,4 | The dashed curve is √x. The start has moved from (0, 0) to (−3, 4).

The outside follows the normal order of operations: multiply first, then add. If you move up by 4 first and flip afterward, the 4 becomes −4, and the graph is in the wrong place.

## Follow a single point

You do not need a formula at all. Take one point, and change its two numbers separately.

::: Only a point
? The point (6, −2) is on the graph of f. Which point is on the graph of g(x) = 3f(x − 1) + 5?
x: 1 to the right, so 7.
y: times 3, then plus 5: −6 + 5 = −1.
= (7, −1)
:::

::: Inside with a factor
? The same point, and g(x) = f(2x).
The inside must be 6 again: 2x = 6, so x = 3.
y does not change.
= (3, −2)
:::

f(2x) does not make the graph wider, but narrower, because x reaches its goal in half the time.

## From the graph to the formula

1. Recognize the basic shape: V, parabola, half a parabola on its side, S-curve.
2. Find the special point: the tip of the V, the vertex, the start, the middle of the S. It gives h and k.
3. From this point, go 1 to the right. How far do you go up or down? That is a.

!fn -2 6 -4 5 1 1 -1.5*abs(x-2)+4 2,4 3,2.5 | The tip is at (2, 4). One step to the right, it is 1.5 lower.

So it is y = −1.5\|x − 2\| + 4. Test it with another point: at x = 4, the formula gives −3 + 4 = 1, and the graph agrees.

For the usual shapes, step 3 works because in x^2, \|x\|, √x, and x^3, the value at 1 is always 1.

## Domain and range move along

√x lives at x ≥ 0 and y ≥ 0. For −2√(x + 3) + 4, the domain is x ≥ −3, since it starts 3 to the left. It is flipped, so it goes **down** from 4: the range is y ≤ 4. You read both from the special point and the direction. No calculation is needed.

## Even and odd

Fold the graph along the y-axis. If it matches, the function is **even**, like x^2 and \|x\|. Turn the page upside down. If the graph looks the same, the function is **odd**, like x^3 and {1/x}.

To check with algebra, put in −x.

::: Look at every sign
? Is f(x) = x^3 − 4x even, odd, or neither?
f(−x) = −x^3 + 4x.
All signs have changed, so this is −f(x).
= odd
:::

If no sign changes, it is even. If only some change, as in x^2 + x, it is neither. For polynomials it is even simpler: only even powers (a plain number counts as x^0) mean even, only odd powers mean odd. Most functions are neither, and that is quite normal.

## Do they all mean the same?

Sometimes two descriptions give the same graph. For y = x^2, "narrower by 2", (2x)^2, is the same as "stretched by 4", 4x^2. For y = \|x\|, a flip over the y-axis changes nothing. If your answer differs from the book, compare one or two points before you cross it out.
