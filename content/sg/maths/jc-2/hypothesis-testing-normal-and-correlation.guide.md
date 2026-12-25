## In court

A judge assumes that the accused is innocent. Only if the evidence would be **very** surprising for an innocent person, he convicts. If the evidence is too weak, he does not say "proved innocent", but "not proved guilty". A hypothesis test works in the same way.

- **H₀**, the null hypothesis: nothing special, always with "="
- **H₁**, the alternative: what is suspected (<, > or ≠)
- **Level of significance** α: how much risk you take of convicting an innocent

## The frame

::: A complete test
? A bubble tea shop claims that a cup holds 500 ml on average. A customer suspects less. 40 cups give x̄ = 497.2 and s^2 = 81. Test at the 5% level.
Let μ be the population mean volume. H₀: μ = 500, H₁: μ < 500
Under H₀, since n = 40 is large, X̄ ~ N(500, {81/40}) approximately by the CLT
z = {497.2 − 500//√(81/40)} = −1.968, p-value = 0.0246
0.0246 < 0.05, so reject H₀
= There is sufficient evidence at the 5% level that the mean volume is less than 500 ml.
:::

Every line gets a mark, so write every line. The last sentence needs four parts: sufficient or insufficient, the level, the **mean**, the context.

## What is the p-value?

The probability, **if H₀ is true**, to get a sample mean at least as extreme as the one observed. Here: if the shop is honest, only 2.46% of all samples of 40 cups would have a mean of 497.2 ml or less.

It is **not** the probability that H₀ is true. This misunderstanding even appears in scientific papers.

α is the probability of rejecting H₀ although it is true. The question "Explain the meaning of 'at the 5% level' in context" wants: "There is a probability of 0.05 that the test concludes that the mean volume is less than 500 ml, when it is in fact 500 ml."

## One tail or two?

| Text | H₁ |
| "has decreased", "overstates" | μ < μ₀ |
| "has increased", "understates" | μ > μ₀ |
| "has changed", "is not", "differs" | μ ≠ μ₀ |

With two tails the p-value is doubled. In our example it would be 0.0492, just barely significant. At 5% still rejected, but it was close.

Decide on H₁ **before** looking at the data. Otherwise you choose the side that suits you.

## Critical region

Instead of the p-value you may ask: for which x̄ would I reject?

::: Boundary
? In the example above, which x̄ lead to rejection at 5%?
z < −1.645
x̄ < 500 − 1.645 × √(81/40)
= x̄ < 497.7 (1 d.p.)
:::

::: Unknown level or n
? With the same data, at which levels α is H₀ rejected?
Whenever α is greater than or equal to the p-value
= α ≥ 2.46%
:::

If you must solve for n, set up the inequality with z and remember to round **up**.

## Which distribution, and why?

| X normal? | σ^2 known? | n | Use |
| yes | yes | any | X̄ is exactly normal |
| no or unknown | yes | large | CLT, with σ^2 |
| any | no | large | CLT, with s^2 in place of σ^2 |

"Is it necessary to assume that the volumes are normally distributed?" With n = 40: "No. Since n is large, the sample mean is approximately normal by the Central Limit Theorem."

## Correlation

The product moment correlation coefficient r lies between −1 and 1 and measures how close the points are to a **straight line**. r = 0 does not mean "no relationship": points on a parabola can have r = 0. So draw the scatter diagram first.

In H2 you calculate r and the regression line with the GC, choose the better model by comparing |r| (is it nearer to 1 for y against ln x?), and judge estimates: inside the data range (interpolation) reliable, outside (extrapolation) not. And correlation does not prove a cause: ice cream sales and drowning accidents both go up when it is hot.

**For your exam:** the questions of this unit also contain a **test** of r (H₀: ρ = 0, with a table of critical values). The 9758 syllabus excludes hypothesis tests on correlation. Do these questions as extra practice in the language of tests: r = 0.41 with the critical value 0.3061 is significant, since 0.41 is greater. Then go back to the tests of a mean, which will certainly come.

## Common mistakes

1. H₀: x̄ = 500. Hypotheses are about μ. x̄ is known.
2. "Accept H₀." Write: do not reject H₀, insufficient evidence.
3. σ^2 not divided by n

## Check yourself

1. X̄ from n = 64 with σ = 8 is 51.5. Test H₀: μ = 50 against H₁: μ > 50 at 10%.
2. The p-value of a two-tail test is 0.08. What would it be with one tail?
3. The test is significant at 1%. Is it at 5%, too?
4. Find the critical region for x̄ in question 1 at the 5% level.

*(1: z = 1.5, p = 0.0668, reject. 2: 0.04, if x̄ lies on the suspected side. 3: yes. 4: x̄ > 51.6)*
