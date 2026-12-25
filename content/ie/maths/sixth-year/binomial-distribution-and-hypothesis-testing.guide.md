## Can Gran really taste the difference?

Gran says she can always tell her own brand of tea from the other one. You make ten cups, toss a coin for each to decide which brand goes in, and she gets 8 right. Is that proof?

Before you answer, suppose she cannot tell at all and is only guessing. How often would a guesser get 8 or more?

::: The guesser
? X is the number right out of 10 with p = 0.5. Find P(X ≥ 8).
P(8) = 45 × 0.5^10, P(9) = 10 × 0.5^10, P(10) = 1 × 0.5^10
56 ÷ 1024
= about 0.055
:::

So about one guesser in eighteen would do as well as Gran. That is suspicious, but it is not very rare. With 9 right it would be about 0.011, or one in ninety-three, and then you should start to believe her.

That is the whole logic of a hypothesis test. **Assume nothing special is going on. Work out how surprising the result would be. Decide.**

## When is it binomial?

The course calls these **Bernoulli trials**. Four things must be true.

- There is a fixed number of trials.
- Each one ends in success or failure.
- The probability of success never changes.
- One trial does not affect another.

Dealing five cards and counting aces is not binomial: the pack changes after every card. Tossing the same coin is.

## The formula, taken apart

P(X = r) = [n over r] × p^r × q^(n − r), with q = 1 − p

| Part | What it does |
| n over r | counts the orders in which it can happen |
| p^r | the successes |
| q^(n − r) | the failures |

Leaving out the first part is the most common slip. The chance of “success, success, failure” is only one of three ways of having two successes in three trials.

::: At least one
? A seed germinates with probability 0.8. Six are planted. What is the probability that at least five come up?
P(5) = 6 × 0.8^5 × 0.2, about 0.393
P(6) = 0.8^6, about 0.262
= about 0.655
:::

## The question they like at Higher Level

*What is the probability that the third success comes on the seventh trial?*

This is not the plain formula. The seventh **must** be a success, so set it aside. In the first six there are exactly two successes, in any order.

::: The third goal
? A player scores a penalty with probability 0.7. Find the probability that the 3rd goal comes on the 5th attempt.
First four attempts: exactly 2 goals, 6 × 0.49 × 0.09, which is 0.2646
Fifth attempt: a goal, × 0.7
= about 0.185
:::

## How this site’s questions differ from Paper 2

The questions above use the binomial distribution itself for a test, with H_0, H_1 and a p-value. That is how it is done in Britain, and it is the clearest way to see what a p-value is.

On the Leaving Certificate you test in other ways:

| Level | Tool |
| Ordinary | margin of error {1//√n} for a proportion |
| Higher | z-scores and a 95% interval, and p-values from the normal tables |

The idea does not change. Suppose a company says that 60% of people like its yoghurt, and in a sample of 400 only 52% do. The margin of error is {1/20}, or 5%. So the interval is 47% to 57%, and 60% lies outside it. Reject the claim at the 5% level.

## What to write at the end

- “There is evidence, at the 5% level, that…” if you reject H_0.
- “There is not enough evidence to reject…” if you do not.

Never write “H_0 is true”. Gran’s 8 out of 10 does not show that she is guessing. It only fails to rule it out. More cups would tell you more, and she will probably not object.

## Check yourself

1. A fair die is thrown 4 times. Find the probability of exactly two sixes.
2. Find the expected number of successes in 50 trials with p = 0.3.
3. In a sample of 900, what is the margin of error at 95% confidence?

*Answers: 1. 6 × 25 over 1296, about 0.116. 2. 15. 3. One thirtieth, about 3.3%.*
