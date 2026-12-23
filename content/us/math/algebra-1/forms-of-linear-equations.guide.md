## One line, three outfits

These three equations describe the **same** line:

- y = −2x + 6
- y − 2 = −2(x − 2)
- 2x + y = 6

!fn -2 5 -2 8 1 1 -2*x+6 A,0,6 B,2,2 C,3,0 | A is easy to see in the first equation, B in the second, and C in the third.

Why does anyone need three? Because each one shows something different for free.

| Form | You can read directly | Use it when |
| y = mx + b | slope and starting value | you graph, or you have a start and a rate |
| y − y_1 = m(x − x_1) | slope and one point | you know a point and a slope |
| Ax + By = C | nothing directly, but both intercepts in seconds | two amounts add up to a total |

So the question is never "which form is right", but "which form is the least work now".

## Point-slope is only the slope formula

The strange looking form y − y_1 = m(x − x_1) is not a new rule. The slope from the point (2, 5) to any other point (x, y) is {y − 5//x − 2}. If this slope is 3, then multiply both sides by x − 2, and you have y − 5 = 3(x − 2). Done.

The two minus signs are part of the form. A negative coordinate turns them into plus.

| Point | Slope | Equation |
| (4, 1) | 3 | y − 1 = 3(x − 4) |
| (−4, 1) | 3 | y − 1 = 3(x + 4) |
| (4, −1) | 3 | y + 1 = 3(x − 4) |

To check the sign, put the point in. For the second row, x = −4 makes the right side 0 and y = 1 makes the left side 0. If you do not get 0 = 0, a sign is wrong.

## From two points to an equation

::: The complete way
? Find the equation of the line through (−2, 11) and (4, −1).
Slope: {−1 − 11//4 − (−2)} is −12 divided by 6, so m = −2.
Point-slope with (4, −1): y + 1 = −2(x − 4).
Distribute: y + 1 = −2x + 8.
= y = −2x + 7
:::

Always test the point that you did **not** use. For x = −2: 4 + 7 = 11. Correct. The point that you used will nearly always fit, so it does not prove much.

## Standard form is made for totals

Apples cost $2 a pound and cherries $5 a pound. You spend exactly $30. That is 2a + 5c = 30, without any rearranging. The intercepts have a meaning too: only apples would be 15 pounds, and only cherries would be 6 pounds.

::: Graph it with two points
? Graph 3x − 4y = 24.
Cover the y-term: 3x = 24, so x = 8. Point (8, 0).
Cover the x-term: −4y = 24, so y = −6. Point (0, −6).
= Draw the line through (8, 0) and (0, −6).
:::

Covering a term with your finger is the same as setting that letter to 0. Take the minus sign along when you cover: it is −4y = 24, not 4y = 24.

To change y = {2/3}x − 5 to standard form, first remove the fraction. Times 3: 3y = 2x − 15. Then bring the letters to one side: −2x + 3y = −15. By custom the first number is positive, so change all the signs: 2x − 3y = 15.

## Parallel and perpendicular

Parallel is easy: same slope, different b. For perpendicular lines, look at one step of a staircase.

!fn -5 5 -5 5 1 1 2*x -0.5*x 1,2 -2,1 | From the center: 1 right and 2 up. Turned by 90 degrees, it is 2 left and 1 up.

When you turn a step by 90 degrees, "across" and "up" trade places, and one of them changes direction. That is why the slope is flipped **and** gets the other sign: 2 becomes −{1/2}.

| Slope | Parallel | Perpendicular |
| 4 | 4 | −{1/4} |
| −{2/3} | −{2/3} | {3/2} |
| 0 (level) | 0 | upright line, no slope |

::: A new line through a point
? Which line is perpendicular to 2x + 6y = 12 and goes through (1, 5)?
First find the slope: 6y = −2x + 12, so y = −{1/3}x + 2.
Perpendicular slope: 3.
y − 5 = 3(x − 1), so y = 3x − 3 + 5.
= y = 3x + 2
:::

Do not read the slope from standard form without rearranging it. In 2x + 6y = 12 the slope is neither 2 nor 6.

## Horizontal and vertical lines

These two are confused all the time. y = 4 means: the height is always 4, and x can be anything. That is a **level** line. x = 4 means: always 4 to the right. That is an **upright** line. It is the only kind of line that has no slope-intercept form, because it has no slope.
