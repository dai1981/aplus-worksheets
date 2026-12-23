## Two words that everybody mixes up

**Mutually exclusive**: if one happens, the other *can’t*. Heads and tails on one toss. In the Venn diagram the circles don’t touch. P(A ∩ B) = 0.

**Independent**: if one happens, the other doesn’t *care*. A six on my dice and a six on yours. P(A ∩ B) = P(A) × P(B).

They sound alike, but they’re nearly opposites. If A and B are mutually exclusive, then A’s happening tells you a lot about B: it’s out! So (if both have a probability above 0) mutually exclusive events are **never** independent.

::: Test both
? P(A) = 0.4, P(B) = 0.35, P(A ∪ B) = 0.61
P(A ∩ B) = 0.4 + 0.35 − 0.61 = 0.14
Not 0: not mutually exclusive.
0.4 × 0.35 = 0.14
= Independent
:::

"Show that A and B are independent" always needs three things: the product, P(A ∩ B), and the words "they are equal".

## Venn diagrams with numbers in them

Now there are *probabilities* in the areas, and altogether they must be 1.

::: With an unknown
? P(A only) = 0.3, P(B only) = 0.2, P(both) = x. A and B are independent. Find x.
(0.3 + x)(0.2 + x) = x
0.06 + 0.5x + x² = x
x² − 0.5x + 0.06 = 0, so (x − 0.2)(x − 0.3) = 0
= x = 0.2 or x = 0.3
:::

Two possible answers. Check: 0.5 × 0.4 = 0.2 ✓ and 0.6 × 0.5 = 0.3 ✓.

::: Three clubs
? In a year group 45% do sport, 30% music, 20% drama. Sport and drama are mutually exclusive. 12% do sport and music, 5% music and drama. How many do nothing?
No area for sport and drama together, and none for all three.
0.45 + 0.3 + 0.2 − 0.12 − 0.05 = 0.78
= 22%
:::

## Discrete random variables

A new word for something you know. X is a number that chance decides, and a table shows you all possibilities.

| x | 1 | 2 | 3 | 4 |
| P(X = x) | k | 2k | 3k | 4k |

10k = 1, so k = 0.1. **The sum is always 1.** Nearly every question begins there.

::: From a formula
? P(X = x) = {c//x} for x = 1, 2, 3, 6. Find c and P(X > 2).
c(1 + {1/2} + {1/3} + {1/6}) = 2c = 1, so c = {1/2}
{1/6} + {1/12}
= c = {1/2}, and P(X > 2) = {1/4}
:::

If all are equally likely, as with a dice, it’s called a **uniform** distribution.

## Trees with more than two stages

::: Until it works
? A key in a bunch of 5 fits. You try them one after another, without trying the same one twice. What’s the probability that the *third* one fits?
{4/5} × {3/4} × {1/3}
= {1/5}
:::

{1/5}, just like the first one! And the second, the fourth and the fifth. Of course: the right key may lie in any place, and no place is special. Often a moment’s thought saves a whole tree.

::: At least one
? How often do you have to throw a dice, so that the probability of at least one six is more than 0.9?
1 − ({5/6})ⁿ > 0.9, so ({5/6})ⁿ < 0.1
n > {log 0.1//log ({5/6})} = 12.6
= 13 times
:::

Logs in a probability question! And careful: log({5/6}) is negative. If you divide by it, the sign turns.

## A gambler who lost, and started a science

In the 1650s the Chevalier de Méré made money by betting that he’d get at least one six in *four* throws. Then he bet on at least one *double* six in 24 throws with two dice. It ought to be the same, he thought: 4 out of 6 is like 24 out of 36. But he lost.

::: Was he right?
? Work out both.
1 − ({5/6})⁴ = 0.518
1 − ({35/36})²⁴ = 0.491
= The first is just above {1/2}, the second just below
:::

He wrote to Blaise Pascal to complain about mathematics. Pascal wrote to Fermat, and in their letters probability theory was born.

## The prosecutor’s mistake

In 1999 the solicitor Sally Clark was found guilty of murdering her two babies. An expert said that the probability of two natural cot deaths in such a family was 1 in 73 million. He’d got that by *squaring* 1 in 8,543. But you may only do this if the two are **independent**. In one family, with the same genes and the same home, they aren’t. The Royal Statistical Society protested in public. After more than three years in prison she was freed. She never recovered from it.

So "assume that they are independent" isn’t a harmless line in a textbook. Always ask *whether it’s true*.
