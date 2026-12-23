## When is it binomial?

Four conditions. If one of them fails, the formula gives you rubbish.

1. A **fixed** number of trials, n.
2. Each has only **two** results: "success" or "not".
3. The probability p stays the **same**.
4. The trials are **independent**.

::: Yes or no?
? a) The number of sixes in 20 throws of a dice. b) The number of throws until the first six. c) Aces among 5 cards dealt from a pack. d) Rainy days next week.
= a) Yes. b) No, n isn’t fixed. c) No, p changes. d) Hardly: rain today makes rain tomorrow more likely.
:::

At A level you’re often asked to *say* which assumptions you’ve made, in the words of the question: "We assume that the passengers turn up independently of each other." Families travel together. So that’s a weak point!

## Where the formula comes from

Take 5 throws, and exactly 2 sixes. One way: 6, 6, x, x, x. Its probability is ({1/6})² × ({5/6})³. But the sixes could be in other places. In how many? Choose 2 of 5 places: ⁵C₂ = 10. So 10 × {1/36} × {125/216} = {1250//7776}, about 0.161.

**ways × successes × failures.** Say that to yourself, and you’ll never forget one of the three.

## Calculator language

It has two buttons: **Bpd** (exactly) and **Bcd** (up to and including). All questions must be translated into these.

| They ask | You type |
| P(X = 4) | Bpd 4 |
| P(X ≤ 4) | Bcd 4 |
| P(X < 4) | Bcd 3 |
| P(X ≥ 4) | 1 − Bcd 3 |
| P(X > 4) | 1 − Bcd 4 |
| P(3 ≤ X ≤ 7) | Bcd 7 − Bcd 2 |

If you’re not sure, write down the numbers 0 1 2 3 4 5 … and underline the ones you want.

## Is the coffee test a fake?

In the 1920s a lady claimed over tea that she could *taste* whether the milk or the tea had been poured in first. The statistician Ronald Fisher didn’t laugh. He asked: how many cups must she get right before we believe her? That was the beginning of the **hypothesis test**.

::: Ten cups
? She gets 8 of 10 right. Is that good enough at the 5% level?
X = number right. If she’s only guessing, X ~ B(10, 0.5).
H₀: p = 0.5. H₁: p > 0.5.
P(X ≥ 8) = 1 − 0.9453 = 0.0547
0.0547 > 0.05. So we do *not* reject H₀.
= There isn’t enough evidence that she can really taste it
:::

Two things are important here.

- **≥ 8, not = 8.** The question is: how surprising is a result *at least as good as this*?
- We haven’t shown that she’s guessing. We’ve only failed to show the opposite. A court doesn’t say "innocent" either. It says "not guilty".

## The critical region

Instead of waiting for a result you can decide *beforehand*: from which number on will I believe her?

P(X ≥ 9) = 0.0107 is below 5%. P(X ≥ 8) = 0.0547 isn’t. So the critical region is **X ≥ 9**. The *actual* significance level is 1.07%: that’s the risk of believing somebody who’s just lucky.

::: Lower tail
? A seed company says that 80% of its seeds grow. You think it’s fewer. Of 20 seeds 12 grow. Test at 5%.
H₀: p = 0.8, H₁: p < 0.8
P(X ≤ 12) = 0.0321
0.0321 < 0.05: reject H₀.
= There is evidence that fewer than 80% grow
:::

## Two tails

"Has it *changed*?" "Is the coin *biased*?" Nobody says in which direction. Then H₁: p ≠ p₀, and you split the 5% into 2.5% at each end.

::: A coin
? 16 throws, 12 heads. Is the coin biased, at the 5% level?
P(X ≥ 12) = 0.0384
Compare with 0.025, not with 0.05!
= Not significant
:::

With a one-tailed test it would have been significant. So you have to decide on the type of test *before* you look at the data. Otherwise you’re cheating yourself.

## How the last lines should sound

1. Compare: "0.0321 < 0.05".
2. Decide: "so reject H₀".
3. In context: "There is evidence that the proportion that grows is *less than 80%*."

Never write "This proves …". At 5% one in twenty tests goes wrong even if everything is in order.

A comic once made a joke of it: scientists test jelly beans of 20 colours, and see, the green ones "cause spots"! Of course they do. If you test 20 colours at 5%, you expect one false alarm. So when a newspaper has a sensational study, ask: how many things did they test before they found this one?
