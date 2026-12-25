## Four stories, four shapes

You have a hostel to pay for, a tower of cubes, a skateboard ramp and a rumour. Each one gives a different kind of curve. If you learn the stories, you will not need to learn the pictures by heart.

| Story | Rule | Shape |
| a ramp that gets steeper | y = x^2 | ∪, two matching sides |
| cubes with side x | y = x^3 | rises on the right, falls away on the left |
| €120 shared by x friends | y = {120//x} | drops fast, then flattens, never reaches 0 |
| a rumour that doubles every hour | y = 2^x | almost flat, then shoots up |

## Look at the left-hand side

For positive x several of these look alike. Negative x tells them apart.

!fn -3 3 -8 8 1 2 x^3 ~x^2 | Solid: x cubed. Dashed: x squared

A negative number squared is positive, so x^2 comes back up on the left. A negative number cubed stays negative, so x^3 goes down. That gives the cubic half-turn symmetry about the origin, instead of a mirror line.

The reciprocal curve has two separate pieces. There is a gap at x = 0, since you cannot share €120 among nobody.

!fn -6 6 -6 6 1 1 4/x | y = 4/x never touches either axis

An exponential such as 2^x never goes below the x-axis at all. For x = −3 it is one eighth: tiny, but still positive.

## Match an equation to a graph in three questions

!flow What happens when x is 0? ; What happens for big positive x? ; What happens for negative x?

::: Use a point to find the missing number
? A curve has the form y = a × 2^x. It passes through (0, 3) and (4, 48). Find a and check.
At x = 0 the power is 1, so y = a. That gives a = 3.
Check with the second point: 2^4 is 16, and 3 × 16 is 48.
= a = 3, so y = 3 × 2^x
:::

The number in front of an exponential is where it starts. It is the height on the y-axis, because any base to the power of zero is 1.

## Tables without tears

Most lost marks in this topic come from the table, not from the drawing. Work the power out first and multiply afterwards.

| x | −2 | −1 | 0 | 1 | 2 |
| x^3 | −8 | −1 | 0 | 1 | 8 |
| 2x^3 | −16 | −2 | 0 | 2 | 16 |
| 2x^3 − 1 | −17 | −3 | −1 | 1 | 15 |

On a calculator put negative numbers in brackets: (−2)^3. Without them, some calculators square or cube first and put the minus on afterwards. For a cube you happen to get the same answer; for a square you do not.

Join the points with one smooth curve. No ruler, no feathery sketching, and no flat bottom on a ∪.

## The race between powers and exponentials

Which is bigger, x^3 or 2^x?

| x | 2 | 5 | 9 | 10 | 20 |
| x^3 | 8 | 125 | 729 | 1,000 | 8,000 |
| 2^x | 4 | 32 | 512 | 1,024 | 1,048,576 |

The cubic is ahead for a long time. Then at x = 10 the doubling catches it and is never caught again. Something that doubles will in the end overtake **any** power of x, however big. That is why a video can sit at a few hundred views for days and then seem to explode.

## Steepness at one point

A curve has a different slope at every point. To estimate it, lay a ruler so that it just touches the curve there, draw that line, and find its slope with rise over run. Use two points far apart on the ruler line, not on the curve. Choosing points close together makes a small reading error into a big one.

At Leaving Certificate you will meet differentiation, which gives this slope exactly.

## What belongs to Junior Cycle?

At Junior Cycle you graph linear and quadratic functions, and at Higher Level simple exponentials with 2^x and 3^x. Cubic graphs come in the senior course. Seeing all four together now makes each of them easier to recognise.

## Check yourself

1. Which of the four families has no point on the y-axis?
2. y = k over x passes through (3, 8). Find y when x = 6.
3. A curve goes through (0, 5) and (1, 15) and has the form a × b^x. Find a and b.

*Answers: 1. The reciprocal curves. 2. k is 24, so y is 4. 3. a = 5 and b = 3.*
