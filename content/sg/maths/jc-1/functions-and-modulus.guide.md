## The first lecture at JC

At O-Level a function was "something with x". In H2 Mathematics a function has **three** parts: a rule, a **domain** (which x are allowed) and the **range** that results. f: x ↦ x^2, x ∈ ℝ and g: x ↦ x^2, x ≥ 0 have the same rule, yet they are different functions. g has an inverse, f has none. Leave out the domain in the exam and you lose a mark.

## Range: draw, do not guess

::: Range of a quadratic
? f: x ↦ x^2 − 4x + 7, 0 ≤ x < 5. Find the range.
(x − 2)^2 + 3. The minimum 3 lies at x = 2, inside the domain.
f(0) = 7, and at the open end the value approaches 12.
= [3, 12)
:::

If you put in only the two ends, you would get 7 to 12 and miss everything between 3 and 7.

## When does an inverse exist?

Exactly when f is **one-to-one**: no value is taken twice. The proof sentence of the exam uses a horizontal line.

- To show "not one-one": name one line that cuts twice. "The line y = 4 cuts the graph of y = x^2 at x = 2 and x = −2, so f is not one-one and f^(−1) does not exist."
- To show "one-one": "Every horizontal line y = k, k in the range, cuts the graph exactly once."

One example is enough for "no", but never for "yes".

::: Restrict and invert
? f: x ↦ x^2 − 4x + 7, x ≤ k. Find the greatest k for which f^(−1) exists, and f^(−1) for this k.
Turning point at x = 2, so k = 2
y = (x − 2)^2 + 3, x − 2 = ±√(y − 3)
x ≤ 2: take the minus sign
= f^(−1)(x) = 2 − √(x − 3), x ≥ 3
:::

The choice of the sign needs a **reason**. The domain of f^(−1) is the range of f, and the other way round.

The graphs of f and f^(−1) are reflections in y = x. To solve f(x) = f^(−1)(x) for an increasing f, solve f(x) = x instead. It is much easier.

And f^(−1)(x) is not {1//f(x)}.

## Composite functions and their gate

fg(x) = f(g(x)): g goes first. What g produces must be accepted by f. So

**fg exists if and only if R_g ⊆ D_f**

::: Does it exist?
? f: x ↦ ln x, x > 0. g: x ↦ x^2 − 1, x ∈ ℝ. Does fg exist?
R_g = [−1, ∞), D_f = (0, ∞)
−1 is in R_g but not in D_f
= No. If g is restricted to x > 1, then fg exists.
:::

The domain of fg is that of g. For the **range** of fg, send R_g through f. Two steps, two small sketches.

::: Undo a composite
? fg(x) = 6x + 5 and f(x) = 2x − 1. Find g(x).
2g(x) − 1 = 6x + 5
= g(x) = 3x + 3
:::

ff^(−1) and f^(−1)f both have the rule x, but not always the same domain.

## The modulus as a distance

|x| is the distance of x from 0, and |x − 3| the distance from 3. So |x − 3| < 2 means "closer than 2 to the number 3": 1 < x < 5. Try to read such lines before you calculate.

Formally, |x| = x for x ≥ 0 and −x for x < 0.

::: Two methods
? Solve |2x − 5| = x + 1.
2x − 5 = x + 1 gives x = 6
2x − 5 = −x − 1 gives x = {4/3}
Test: 7 = 7, and |−{7/3}| = {7/3}
= x = 6 or x = {4/3}
:::

The test is not decoration. For |2x − 5| = x − 4 the same steps give 1 and 3, and both fail, since the right side would be negative.

::: Inequality with a sketch
? Solve |2x − 5| > x + 1.
The V-shape lies above the line outside the two crossing points.
= x < {4/3} or x > 6
:::

!fn -1 8 0 10 1 2 abs(2*x-5) x+1 A,1.333,2.333 B,6,7 | The V-shape y = |2x − 5| and the line y = x + 1

**f(|x|) or |f(x)|?** For |f(x)| everything below the x-axis is folded up. For f(|x|) the left side is thrown away and the right side is mirrored.

## Common mistakes

1. "R_f ⊆ D_g" for fg. Ask who goes first.
2. ± left in the inverse
3. Range given in x, domain given in y

## Check yourself

1. f: x ↦ {1//x − 2}, x > 2. Find f^(−1) and its domain.
2. f: x ↦ √x, x ≥ 0 and g: x ↦ 4 − x^2, x ∈ ℝ. Does fg exist?
3. Solve |x + 1| = |2x − 4|.
4. Write −3 ≤ x ≤ 11 with a modulus.

*(1: 2 + {1//x}, x > 0. 2: no, −5 is in R_g. 3: 5 or 1. 4: |x − 4| ≤ 7)*

