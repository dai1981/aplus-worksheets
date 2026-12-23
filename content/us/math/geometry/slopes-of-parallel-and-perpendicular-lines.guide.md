## Slope is a direction

Forget the position of a line for a moment. The slope only tells you which way it points. Two lines that point the same way never meet: they are parallel. To make a perpendicular line, you turn the direction by 90 degrees.

Take the direction "3 right, 2 up". Turn your paper by a quarter turn. The 3 now goes up, and the 2 goes to the left. The new direction is "2 left, 3 up".

!geo -O=0,0 -A=3,0 -B=3,2 -C=0,3 -D=-2,3 OA:3 AB:2 OC:3 CD:2 OB> OD> <BOD | The same triangle, turned by 90 degrees. Slope {2/3} becomes −{3/2}.

So the numbers trade places, and one of them changes its direction. "Flip and change the sign" is a quarter turn, written with numbers.

| Slope | First flip | Then the sign |
| {5/4} | {4/5} | −{4/5} |
| −6, or −{6/1} | −{1/6} | {1/6} |
| {1/3} | 3 | −3 |
| −0.4, or −{2/5} | −{5/2} | {5/2} |

Test your answer by multiplying: {5/4} × (−{4/5}) = −1. If you do not get −1, one of the two steps is missing.

With letters, this is already the proof. The direction "a right, b up" has the slope {b//a}. After a quarter turn it is "b left, a up", with the slope −{a//b}. Their product is {b//a} × (−{a//b}) = −1, whatever a and b are. It only needs a and b not to be 0, and that is the exception in the next section.

## Two lines without a product

A level line has slope 0, and an upright line has no slope. They are perpendicular, but there is no product to test. So treat these separately.

::: Level and upright
? Which line goes through (4, −7) and is perpendicular to y = 2?
y = 2 is level, so the perpendicular line is upright.
Upright lines have the form x = a number. Take the x of the point.
= x = 4
:::

The line parallel to y = 2 through the same point is y = −7. Make a small sketch, and you will never swap the two.

## Same slope: parallel or the same?

::: Look at b as well
? 6x − 4y = 8 and y = 1.5x − 2: parallel, perpendicular, or neither?
Solve the first one for y: −4y = −6x + 8, so y = 1.5x − 2.
The slopes agree, and the intercepts agree, too.
= None of them. It is the same line.
:::

For parallel lines you need equal slopes **and** different intercepts.

For lines in standard form there is a quick way. Compare the numbers in front of the letters. 3x + 5y = 9 and 3x + 5y = −2 are parallel. 3x + 5y = 9 and 5x − 3y = 1 are perpendicular: the numbers traded places, and one sign changed. It is the quarter turn again.

## A line through a given point

::: Parallel
? Find the line through (−3, 5), parallel to 2x + 3y = 6.
Slope: 3y = −2x + 6, so −{2/3}.
Put the point into y = −{2/3}x + b: 5 = 2 + b.
= y = −{2/3}x + 3
:::

::: Perpendicular
? Find the line through (−3, 5), perpendicular to 2x + 3y = 6.
Perpendicular slope: {3/2}.
5 = {3/2} × (−3) + b, so 5 = −4.5 + b and b = 9.5.
= y = {3/2}x + 9.5
:::

What does the old line give to the new one? Only its slope. Its intercept, 2 in this example, has nothing to do with the new line. Copying it is the most common mistake on this page.

## Figures with four corners

Slopes can prove what a drawing only suggests.

::: What is ABCD?
? A(0, 0), B(4, 2), C(3, 4), D(−1, 2)
AB: {2/4} = {1/2}. BC: 2 up, 1 left, so −2.
CD: from C to D, 2 down and 4 left, so {1/2}. DA: from D to A, 2 down and 1 right, so −2.
Opposite sides are parallel, and {1/2} × (−2) = −1.
= a rectangle
:::

| To prove | Show with slopes |
| parallelogram | both pairs of opposite sides have equal slopes |
| rectangle | the same, and two neighbors have the product −1 |
| trapezoid | exactly one pair of equal slopes |
| right triangle | two sides with the product −1 |

Is the rectangle even a square? Slopes cannot tell you, because they do not know about lengths. For that you need the distance formula: AB is √20 and BC is √5. It is not a square.

## The shortest way to a line

You stand in a field at (6, 1), and a straight road runs along y = 2x + 4. What is the shortest way to the road? The perpendicular one. Its slope is −{1/2}, so your path is y = −{1/2}x + 4. Where do the two lines meet? 2x + 4 = −{1/2}x + 4 gives x = 0, so you reach the road at (0, 4). The distance is √(36 + 9) = √45, about 6.7.

This is how "the distance from a point to a line" is defined, and it uses the whole chapter in one problem: slope, perpendicular, equation, crossing point, distance.
