## The way back

f turns Celsius into Fahrenheit: × 1.8, then + 32. What does the way back look like? − 32, then ÷ 1.8. That's the **inverse** function, f^(−1). It undoes whatever f did.

!flow 20 °C ; × 1.8 ; + 32 ; 68 °F | Backward: 68 − 32 = 36, 36 ÷ 1.8 = 20.

f^(−1) isn't {1/f}! The −1 here isn't an exponent. It means "the other way."

## Swap and solve

If (2, 11) lies on f, then (11, 2) lies on f^(−1). Input and output change places. So:

::: Find the inverse
? f(x) = 4x + 3
y = 4x + 3
Swap: x = 4y + 3
Solve: y = {x − 3//4}
= f⁻¹(x) = {x − 3//4}
:::

Test it with one number: f(2) = 11, and {11 − 3//4} = 2. Back home!

::: With a fraction
? g(x) = {2x + 1//x − 3}
x(y − 3) = 2y + 1
xy − 2y = 3x + 1
y(x − 2) = 3x + 1
= g⁻¹(x) = {3x + 1//x − 2}
:::

All the y's to one side, pull out the y, divide.

## The mirror

Swapping x and y means reflecting in the line y = x. Fold your sheet along this line, and f lies on f^(−1).

!fn 0 9 0 9 1 1 0.5*x+4 2*x-8 ~x | f(x) = 0.5x + 4, its inverse 2x − 8, and the mirror y = x between them.

Domain and range swap, too. If f takes hours from 0 to 5 and gives dollars from 20 to 95, f^(−1) takes dollars from 20 to 95 and gives hours from 0 to 5.

## Not everyone has a way back

f(x) = x². f(3) = 9 and f(−3) = 9. Now tell me: where did the 9 come from? You can't know. The inverse of a parabola isn't a function.

Way out: allow only one half. For x ≥ 0 the inverse is √x. For x ≤ 0 it's −√x.

**In the graph:** if a *horizontal* ruler hits the curve twice, there's no inverse function.

::: Half a parabola
? f(x) = (x − 1)² + 4, x ≥ 1
x = (y − 1)² + 4 → y − 1 = √(x − 4)
= f⁻¹(x) = √(x − 4) + 1, for x ≥ 4
:::

Plus or minus? Look at the domain: y must be at least 1. So plus.

## One machine after another

f(g(x)): first g, then f. From the inside out.

::: Order matters
? f(x) = 2x + 3 and g(x) = x²
f(g(4)) = f(16) = 35
g(f(4)) = g(11) = 121
= not the same!
:::

First socks then shoes isn't first shoes then socks. As formulas: f(g(x)) = 2x² + 3 and g(f(x)) = (2x + 3)².

And here's the best test for inverses: **f(f^(−1)(x)) = x.** There and back, and you're standing where you began. For f(x) = 4x + 3: 4 × {x − 3//4} + 3 = x − 3 + 3 = x. Proved for *all* numbers, not only for one.

## Where do you need it?

- A taxi: C(d) = 4 + 2d. The inverse tells you how far you get for $20. (8 km.)
- Secret codes: the sender uses f, the receiver f^(−1).
- Currency: from dollars into euros and back.

::: Your own code
? A = 1, B = 2, ... Encode with f(x) = 3x + 5. The message arrives as 29, 20.
f⁻¹(x) = {x − 5//3}
24 ÷ 3 = 8 and 15 ÷ 3 = 5
= H, E
:::

Find a rule, write a message, give your friends only the function. Whoever finds the inverse can read it.

## For the course

MCR3U expects numbers, graphs and algebra for the inverses of *linear and quadratic* functions, and the link between domain and range. Composition, f(g(x)), really belongs to Grade 12 (MHF4U). Here it's the tool to check your inverse. Nice to have it a year early.
