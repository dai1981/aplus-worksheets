## Two machines in a row

A function is a machine: a number goes in, another one comes out. Now put two machines behind each other. What the first one produces falls directly into the second one.

A store gives a discount of $10 and also adds 8 percent tax. Discount: d(x) = x − 10. Tax: t(x) = 1.08x. For a jacket of $60:

- first the discount, then the tax: t(d(60)) = t(50) = 54
- first the tax, then the discount: d(t(60)) = d(64.80) = 54.80

The order makes a difference. In f(g(x)), the machine that stands **closest to x** works first. We read from left to right, but we calculate from the inside out.

::: One number at a time
? f(x) = x^2 − 3 and g(x) = 5 − 2x. Find f(g(4)) and g(f(4)).
g(4) = −3, and f(−3) = 9 − 3 = 6.
f(4) = 13, and g(13) = 5 − 26 = −21.
= 6 and −21
:::

And f(4) × g(4) = 13 × (−3) = −39 is something else again. f(g(x)) is not a multiplication, even if it looks a little like one.

## Writing the whole machine

Put empty parentheses everywhere where the outer function has its x. Then fill in the inner function.

::: Empty parentheses
? f(x) = x^2 + 4x and g(x) = x − 3. Find f(g(x)).
f( ) = ( )^2 + 4( ).
(x − 3)^2 + 4(x − 3).
x^2 − 6x + 9 + 4x − 12.
= x^2 − 2x − 3
:::

Test the result with a simple number. For x = 5: g(5) = 2 and f(2) = 12. In the answer: 25 − 10 − 3 = 12. It fits.

The other way around, you can take a complicated function apart. h(x) = √(3x + 1): first 3x + 1, then the root. So the inner function is g(x) = 3x + 1 and the outer one is f(x) = √x. Ask yourself: if I typed it into a calculator, what would I do last? That is the outer function.

## The inverse walks backward

In the morning you put on socks, then shoes. In the evening it goes the other way: first the shoes off, then the socks. An inverse undoes everything, **in reverse order**.

| f(x) = 4x + 7 | f^(−1) |
| 1. times 4 | 1. minus 7 |
| 2. plus 7 | 2. divided by 4 |

So f^(−1)(x) = {x − 7//4}. For simple functions you can find the inverse just by saying the steps aloud.

If x appears in a more difficult way, use the method with swapping: write y, swap x and y, solve for y.

::: Swap and solve
? Find the inverse of f(x) = {2x + 1//x − 3}.
Swap: x = {2y + 1//y − 3}.
x(y − 3) = 2y + 1, so xy − 3x = 2y + 1.
All y to one side: xy − 2y = 3x + 1, so y(x − 2) = 3x + 1.
= f^(−1)(x) = {3x + 1//x − 2}
:::

Why do we swap? Because input and output trade their jobs. That is all an inverse does.

## No formula? No problem

Often you do not need the inverse function at all. A table is enough.

| x | 1 | 3 | 5 | 7 |
| f(x) | 2 | 8 | 1 | 4 |

::: Read it backward
? Use the table. Find f^(−1)(8) and f(f^(−1)(2)).
Which x gives 8? In the second row, find 8, and look up.
f after f^(−1) always gives back the same number.
= f^(−1)(8) = 3, and f(f^(−1)(2)) = 2
:::

If the point (3, 8) is on the graph of f, then (8, 3) is on the graph of the inverse. So the two graphs are mirror images, and the mirror is the line y = x.

!fn -4 10 -4 10 2 2 2*x+2 x/2-1 ~x 3,8 8,3 | f(x) = 2x + 2 and its inverse. Fold the paper along the dashed line, and they match.

## Not every machine can run backward

The machine "square it" turns both 3 and −3 into 9. If you get a 9 and must go back, which one was it? You cannot know. So x^2 has no inverse function, unless you agree to use only x ≥ 0. Then √x is the inverse.

In a graph you see this with the **horizontal line test**. If a horizontal line hits the graph twice, two inputs have the same output, and there is no way back.

## Prove that they belong together

::: Both ways
? Are f(x) = 3x − 12 and g(x) = {1/3}x + 4 inverses?
f(g(x)) = 3({1/3}x + 4) − 12 = x + 12 − 12 = x.
g(f(x)) = {1/3}(3x − 12) + 4 = x − 4 + 4 = x.
= Yes
:::

Both lines must end with exactly x. If you get x + 8 or 2x, they are not inverses.

## Where you already use it

C = {5/9}(F − 32) turns Fahrenheit into Celsius. The inverse, F = {9/5}C + 32, goes back: 32 was subtracted first, so it is added last. Secret messages work the same way. One function locks the text, and its inverse unlocks it. If you can find the inverse easily, the code is bad.

And do not let f^(−1) fool you. For numbers, 5^(−1) is {1/5}. For functions, the small −1 means "backward", and never "one divided by".
