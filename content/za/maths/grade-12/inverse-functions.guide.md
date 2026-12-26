## Swap the jobs

A function turns x into y. The **inverse** turns y back into x. So swap x and y and make y the subject again. The graph is reflected in the line **y = x**.

::: Inverse of f(x) = 3x − 3
? First swap, then solve.
x = 3y − 3
x + 3 = 3y
y = {x + 3//3}
= f⁻¹(x) = {1/3}x + 1
:::

f⁻¹ is not {1//f}. The −1 is a name and not an exponent.

## What changes places

| f | f⁻¹ |
| point (2; 5) | point (5; 2) |
| domain | range |
| range | domain |
| x-intercept | y-intercept |
| asymptote y = 0 | asymptote x = 0 |

Where f and f⁻¹ cross, they often do so on y = x. So you may solve f(x) = x instead of f(x) = f⁻¹(x) (for increasing functions).

## When is the inverse a function?

Vertical line test for a graph: does each x have only one y? For the *inverse* you can test the original with a **horizontal** line. If it cuts twice, the inverse is no function.

y = 2x² is cut twice. Its inverse y = ±√({x/2}) gives two values for x = 8. The way out: **restrict the domain**.

!fn -1 5 -1 5 1 1 x^2/2 sqrt(2*x) x | y = x²/2 for x ≥ 0 and its inverse y = √(2x), mirrored in y = x.

For x ≥ 0 take +√, for x ≤ 0 take −√. The range of f⁻¹ is the domain of f: therefore the sign is no matter of taste.

f(x) = {1/3}x², x ≤ 0. x = {1/3}y², y² = 3x, y = −√(3x), x ≥ 0.

## Restrict correctly

"Give one way in which the domain of f can be restricted" → x ≥ 0 or x ≤ 0. The boundary is the x of the *turning point*.

## Exponential turns into log

y = 2ˣ: swap: x = 2ʸ. For this there was no way to solve for y. So a new word was invented: y = log₂ x. That is the next page.

## Reading inequalities

f⁻¹(x) > 0, f(x) ≥ f⁻¹(x): sketch both, mark y = x, read off the x-values.

## Secret post

Caesar’s cipher gives each letter a number (A = 0 … Z = 25) and uses f(x) = x + 3. Encrypt a word. What is f⁻¹, and what happens with X, Y, Z? (Remainder after dividing by 26.) Now try f(x) = 5x + 8. Encrypt "UBUNTU". Your partner decrypts by swapping and solving. For that he must "divide by 5" with remainders: 21 does it, because 5 × 21 = 105 leaves the remainder 1. Then try f(x) = 2x. Why can nobody decrypt it with certainty? Which two letters get the same number? Say it in the language of this page: the horizontal line test has failed.
