## A brewer who wasn’t allowed to say his name

In 1908 a paper about small samples appeared, signed "Student". Behind it was William Gosset, born in Canterbury, head of experiments at the Guinness brewery in Dublin. The brewery didn’t want anybody to know that it used statistics to make better beer. His question was a simple one: "I’ve only got a few barrels. How sure can I be about the *rest*?" It’s the question of this whole chapter.

## The mean of many wobbles less

A single bag of crisps may well have 24 g instead of 25. But if the *average* of 40 bags is 24 g, something’s wrong.

If X ~ N(μ, σ²), then the mean of n values has the distribution

**X̄ ~ N(μ, {σ²//n})**, so its standard deviation is {σ//√n}.

Why the root? If you add up n values, the *variances* add up: nσ². The mean divides by n, so its variance is divided by n²: {nσ²//n²} = {σ²//n} ∎

It has a bitter consequence: to be **twice** as exact, you need **four times** as many. That’s why opinion polls stop at about 1,000 people.

## A complete test

::: Too few crisps?
? A bag is supposed to hold 25 g, with σ = 0.8 g. A customer suspects that it’s less. 40 bags have a mean of 24.7 g. Test at the 5% level.
H₀: μ = 25. H₁: μ < 25. (One-tailed.)
If H₀ is true, X̄ ~ N(25, {0.8²//40})
{σ//√n} = 0.1265, so z = {−0.3//0.1265} = −2.37
P(X̄ ≤ 24.7) = 0.0089 < 0.05
= Reject H₀. There’s evidence that the mean mass is less than 25 g
:::

The five steps are always these: hypotheses, distribution, probability (or z), compare, a sentence **in context**.

What costs marks:

- H₀ with X̄ or in words. It’s about **μ**, the mean of *all* bags. You know the mean of the 40.
- σ instead of {σ//√n}.
- "This proves that …" No. "There’s (not) enough evidence that …"

::: Or with the critical region
? For which means would you reject H₀?
z < −1.6449: X̄ < 25 − 1.6449 × 0.1265
= Below 24.79 g
:::

Both ways lead to the same result: 24.7 lies below 24.79.

## One tail or two?

| The question says | H₁ | At 5% |
| "has decreased", "is less" | μ < … | all 5% on the left |
| "has increased" | μ > … | all 5% on the right |
| "has changed", "is different" | μ ≠ … | 2.5% on each side |

Decide it *before* you look at the data. If you first see that the mean is smaller and then choose "less", you’ve made it easier for yourself.

## The size of the sample decides

Again 24.7 g, but only from **4** bags. z = −0.75, and p = 0.227. Not significant. The same mean!

And the other way round: 10,000 bags with a mean of 24.98 g. z = −2.5. Highly significant! But who’d care about 0.02 g? **"Significant" doesn’t mean "important".** It only means: "It’s hardly a coincidence." Always ask, too, *how large* the difference is.

And p = 0.0089 doesn’t mean "H₀ is true with a probability of 0.9%". It means: "**If** H₀ were true, you’d get something like this in only 0.9% of cases." Even scientists mix this up.

## Is there a connection?

The correlation coefficient r lies between −1 and 1. It measures how close the points lie to a **straight line**. Your calculator gives you r. The question: could it be a coincidence?

- r is the value for your *sample*.
- **ρ** (rho) is the one for the whole *population*.
- H₀: **ρ = 0**. There’s no connection.

::: Sleep and mistakes
? For 10 pupils, hours of sleep and mistakes in a test have r = −0.61. Is there evidence of a negative correlation at 5%? (Critical value for n = 10, one tail: 0.5494)
H₀: ρ = 0. H₁: ρ < 0.
0.61 > 0.5494 (compare without the minus)
= Reject H₀: there’s evidence that more sleep goes with fewer mistakes
:::

With a *two-tailed* test the critical value would be 0.6319, and the same r would no longer be enough. And with only 5 pupils you’d need 0.8054. Few points quickly lie on a line by accident: two always do!

## What r doesn’t see

- **Curves.** The points (−2, 4), (−1, 1), (0, 0), (1, 1), (2, 4) lie perfectly on y = x². And r? Exactly 0. So *first draw, then calculate*.
- **One outlier** can make a connection or destroy it.
- **Causes.** "More sleep *leads to* fewer mistakes" isn’t what you’ve shown. Perhaps those who are worried sleep badly *and* make mistakes.

## Twenty questions

If you test at the 5% level, then in 1 of 20 cases you’ll shout "Found something!" although there’s nothing. That’s agreed in advance, it isn’t a mistake. But what if somebody tests 20 foods at the same time, and one of them seems to make you clever? Probably chance. So respectable researchers now write down beforehand what they’re going to test. If you read "Study shows …" in the paper tomorrow, there are three good questions: How many people? How large is the effect? And how many other things did they look at?
