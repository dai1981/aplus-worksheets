## Is it binomial?

12 students take a multiple-choice quiz with 10 questions, 4 options each, and guess everything. The number of correct answers of one student follows a binomial distribution. Before you use any formula, the examiner wants to know **why**. Four conditions, in the words of the question:

1. a fixed number n of trials (10 questions)
2. two outcomes each (right or wrong)
3. the probability p is the **same** for each (0.25)
4. the trials are **independent** (one guess does not influence the next)

Typical question: "State two assumptions **in context**." "The trials are independent" scores nothing. "Whether one student is late does not depend on whether another is late" does. And often: "Why may this not be true?" They come by the same bus.

## The formula and where it comes from

P(X = r) = ⁿC_r p^r (1 − p)^(n − r)

One particular order, first r hits, then n − r misses, has the probability p^r(1 − p)^(n − r). There are ⁿC_r orders. That is all.

::: Quiz
? X ~ B(10, 0.25). Find P(X = 3) and P(X ≥ 4).
P(X = 3) = 120 × 0.25^3 × 0.75^7 = 0.250
P(X ≥ 4) = 1 − P(X ≤ 3) = 1 − 0.7759
= 0.250 and 0.224 (3 s.f.)
:::

GC: binompdf for "exactly", binomcdf for "at most". The calculator knows only ≤. So translate:

| Text | Type |
| fewer than 4 | P(X ≤ 3) |
| at least 4 | 1 − P(X ≤ 3) |
| more than 4 | 1 − P(X ≤ 4) |
| from 2 to 5 | P(X ≤ 5) − P(X ≤ 1) |

## Mean and variance

E(X) = np, Var(X) = np(1 − p)

::: Why np
? Show that E(X) = np.
Let X₁ be 1 if the first trial succeeds, otherwise 0. E(X₁) = 1 × p + 0 × (1 − p) = p
X = X₁ + X₂ + … + X_n
= E(X) = p + p + … + p = np
:::

Each X₁ has the variance p − p^2 = p(1 − p), and because of the independence the variances add up, too.

::: Backwards
? X is binomial with mean 6 and variance 4.2. Find n and p.
1 − p = {4.2/6} = 0.7
= p = 0.3, n = 20
:::

## Unknown n

::: At least one
? 3% of the eggs from a farm are cracked. How many must you buy so that you have a cracked one with a probability of more than 0.9?
1 − 0.97^n > 0.9
0.97^n < 0.1
n > {ln 0.1//ln 0.97} = 75.6
= at least 76
:::

If it is not "at least one", make a table on the GC with n as the variable and show the two neighbouring lines.

## Two layers

::: Box in a box
? 12 students each guess on the quiz. P(at least 3 of them score 4 or more)?
New success: "student has 4 or more", p = 0.2241
Y ~ B(12, 0.2241)
1 − P(Y ≤ 2)
= 0.525 (3 s.f.)
:::

The result of the first layer becomes the p of the second. Use at least 5 significant figures for it. This two-layer question comes nearly every year.

## The most likely value

It lies near np. Compare neighbours: P(X = r) < P(X = r + 1) as long as r + 1 < (n + 1)p. For n = 10, p = 0.25: (n + 1)p = 2.75, so the most likely number is 2.

## Hypothesis tests for a proportion

Is a spinner fair? H₀: p = 0.25, against H₁: p > 0.25. Suppose in 20 spins red comes 9 times. Under H₀, P(X ≥ 9) = 0.0409. This is less than 5%, so you reject H₀ at the 5% level.

**For your exam:** in H2 Mathematics (9758) the hypothesis tests are about a population **mean**, using the normal distribution. The test above is not asked there. But it is the simplest way to understand what every test does: assume H₀, and ask how surprising the result would be. If you have got it here, the unit on testing the mean will be easy.

Note: P(X ≥ 9), not P(X = 9). "As surprising or even more surprising."

## Common mistakes

1. P(X ≥ 4) = 1 − P(X ≤ 4)
2. "Without replacement" from a small group treated as binomial: p changes
3. p rounded too early in two-layer questions

## Check yourself

1. X ~ B(8, 0.4). Find P(X = 2) and P(X ≥ 1).
2. Find the standard deviation of B(50, 0.2).
3. 5 cards are drawn from a pack without replacement. Is the number of hearts binomial?
4. For which p is the variance of B(n, p) greatest?

*(1: 0.209 and 0.983. 2: √8 = 2.83. 3: no, p is not constant. 4: p = 0.5)*
