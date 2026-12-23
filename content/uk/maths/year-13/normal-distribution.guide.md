## A bell from Edinburgh

In 1817 a Scottish medical journal printed the chest measurements of 5,738 soldiers. Nobody took much notice. Thirty years later the Belgian Adolphe Quetelet drew them, and saw a bell: most of them close to 40 inches, fewer and fewer to both sides, very evenly. It was the same curve that astronomers knew from their measuring errors. Since then people have found it everywhere: heights, masses of loaves, noise in an electronic circuit.

Why so often? Whenever *many small independent causes* add up, this shape appears.

## What N(μ, σ²) tells you

- μ: where the middle is. Mean = median = mode.
- σ: how wide it is. The two **points of inflexion** lie exactly at μ − σ and μ + σ. So you can see σ in a drawing!
- The whole area is 1. **Area = probability.**

!fn -4 4 0 0.5 1 0.1 0.399*2.71828^(-x*x/2) | The standard one: μ = 0 and σ = 1. At −1 and 1 the bend changes from a hill to a bowl.

68%, 95%, 99.7% lie within 1, 2 and 3 σ. This isn’t something to calculate with in the exam, but it’s a wonderful check.

**Trap:** N(50, 16) has σ = **4**. The second number is the *variance*.

And P(X = 50) = 0. A single line has no area. So it makes no difference whether you write < or ≤. (With the binomial distribution it makes a huge difference!)

## Draw, shade, then type

::: Forwards
? A dairy fills pint bottles (568 ml). The machine gives N(572, 2.5²). How many bottles have too little?
z = {568 − 572//2.5} = −1.6
Shade on the left: a small piece.
= 0.0548, so about 5.5%
:::

::: In between
? P(570 < X < 575)
= P(X < 575) − P(X < 570) = 0.8849 − 0.2119
= 0.673
:::

## Backwards: from the area to the value

Your calculator’s "inverse normal" wants the area on the **left**. If the question says "the top 10%", then you type 0.9.

::: How should they set the machine?
? Only 2% of the bottles may have too little. σ stays 2.5. Find the new μ.
P(Z < z) = 0.02: z = −2.0537
{568 − μ//2.5} = −2.0537
μ = 568 + 2.0537 × 2.5
= 573.1 ml
:::

1.1 ml more doesn’t sound like much. With a million bottles a day it’s 1,100 litres of milk. A *better* machine with a smaller σ would be cheaper in the long run.

::: Two unknowns
? P(X < 30) = 0.1 and P(X > 50) = 0.05. Find μ and σ.
30 − μ = −1.2816σ
50 − μ = 1.6449σ
Subtract: 20 = 2.9265σ
= σ = 6.83 and μ = 38.8
:::

If μ or σ is unknown, you **must** use Z. And look at the sign: 30 lies on the left, so its z is negative. If you forget that, σ comes out wrong, often negative. That can’t be.

## Why z at all?

z says: "How many σ from the middle?" So you can compare things that have nothing to do with each other.

::: Which was the better result?
? Isla: 68 in physics (mean 60, σ 10). Theo: 61 in French (mean 52, σ 6).
{8/10} = 0.8 and {9/6} = 1.5
= Theo’s
:::

## Instead of the binomial

If n is large and p isn’t far from 0.5, B(n, p) looks like a bell, with μ = np and σ² = np(1 − p).

::: 100 coins
? What’s the probability of at least 60 heads?
N(50, 25). The bar of 60 begins at **59.5**.
z = {59.5 − 50//5} = 1.9
= 0.0287 (exactly: 0.0284)
:::

That half is called the *continuity correction*. The binomial has bars, the bell has none. If you leave it out, you cut the bar of 60 in the middle.

## When the bell is the wrong model

You’ll be asked: "Is a normal distribution suitable?" Look for:

- **Symmetry**: mean and median about the same?
- **One** hump in the middle?
- Nearly everything within μ ± 3σ? And does that make sense?

::: Waiting times
? The waiting time at a surgery has a mean of 12 minutes and σ = 9. Is it normal?
12 − 2 × 9 = −6
= No. Negative times would be quite likely
:::

Salaries aren’t normal either: a few very rich people pull a long tail to the right. In 2008 many banks had treated the movements of prices as if they were normal. According to their models, days like those in the financial crisis should have happened less than once in the lifetime of the universe. They happened several times in one *week*. The formula wasn’t wrong. The assumption was.
