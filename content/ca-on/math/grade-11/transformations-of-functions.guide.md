## One graph, a thousand children

If you know the graph of √x, you know the graph of −2√(x − 3) + 5 as well. You only have to move it, stretch it, flip it.

**y = a·f(k(x − d)) + c**

| Letter | Where | What it does |
| a | outside | × a vertically. Negative: flip in the x-axis |
| c | outside | up or down c |
| k | inside | horizontally × {1/k}. Negative: flip in the y-axis |
| d | inside | right or left d |

*Outside* changes y and does what you'd expect. *Inside* changes x and does the *opposite*: x − 3 goes to the right, 2x makes the graph *narrower*.

## Why the opposite?

Take g(x) = f(x − 3). To get what f shows at 0, you have to put 3 into g. So everything happens 3 later: to the right. If your friend sets her clock 3 hours ahead, she sees noon before it's noon.

And f(2x)? What f does at x = 6 happens at x = 3 already. Everything's twice as fast, so the picture is half as wide.

!fn -1 9 -4 6 1 1 x^0.5 -2*(x-3)^0.5+5 .,0,0 .,3,5 | Green: y = √x. Orange: y = −2√(x − 3) + 5. It is flipped, twice as steep, 3 right and 5 up. The start has moved from (0, 0) to (3, 5).

## Move the points

Each point (x, y) of f goes to **({x/k} + d, ay + c)**. That's the whole unit in one line.

::: Three points are enough
? y = −2√(x − 3) + 5, from √x: (0, 0), (1, 1), (4, 2)
x: + 3. y: × (−2), then + 5
= (3, 5), (4, 3), (7, 1)
:::

Draw those, connect them, done.

::: With k
? The point (6, −4) is on f. Where does it go in y = 3f(2(x + 1)) − 5?
x: 6 ÷ 2 − 1 = 2
y: 3 × (−4) − 5 = −17
= (2, −17)
:::

**Order:** first multiply (stretch, flip), then add (move). Like in BEDMAS.

## Factor before you read

y = f(2x − 6) looks like "6 to the right." Wrong! 2x − 6 = 2(x − 3). So horizontal compression by {1/2} and then **3** to the right. The number in front of x must always be pulled out first.

And y = f(4 − x)? That's f(−(x − 4)): flipped in the y-axis, then 4 to the right.

## In words

"y = −{1/2}f(x + 4) − 1":

- reflected in the x-axis
- vertically compressed by a factor of {1/2}
- 4 left
- 1 down

Say "reflect in the *x-axis*," not only "flip." Markers want to know which one.

## Even or odd?

- **Even:** f(−x) = f(x). Mirror symmetry in the y-axis: x², |x|, x⁴ + 1.
- **Odd:** f(−x) = −f(x). Turn by 180° around the origin and nothing changes: x³, {1/x}, x³ − 2x.
- Most are neither: x² + x.

For even functions the flip in the y-axis is invisible. Clever, isn't it?

## What happens to the domain?

√x has x ≥ 0 and y ≥ 0. For −2√(x − 3) + 5: start at (3, 5), to the right, down. So x ≥ 3 and y ≤ 5. The starting point travels along and brings the sets with it.

## The moving animal

In Desmos draw a simple shape from three functions, let's say a fish. Then type f(x) for one of them and add sliders for a, k, d and c. Make it swim right, dive, turn around (which letter is that?). Can you make it shrink without changing its place?

## For the course

MCR3U uses a, k, d and c exactly like that, with the functions x, x², √x and {1/x}. In other books you'll find b instead of k, h instead of d and k instead of c. Same thing. Before you copy anything from a video, check which letter is which.
