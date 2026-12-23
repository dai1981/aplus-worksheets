## "Given that" makes the world smaller

P(A | B): "the probability of A, **if you already know that B has happened**." You throw away everything that isn’t B. What remains is your whole new world. How much of *it* is A?

**P(A | B) = {P(A ∩ B)//P(B)}**

On top: both. Below: the new world. So what stands *after* the line comes to the bottom.

::: In a table you hardly need a formula
? 200 sixth-formers: 48 of the 110 girls and 36 of the 90 boys do maths. One of them does maths. How likely is it that it’s a girl?
The new world: 48 + 36 = 84 people
{48/84}
= {4/7}
:::

And the other way: "It’s a girl. How likely is it that she does maths?" {48/110} = {24/55}. **P(A | B) isn’t P(B | A).** All penguins are birds, but few birds are penguins.

## Everything out of three numbers

::: Fill in the Venn diagram first
? P(A) = 0.5, P(B) = 0.4, P(A | B) = 0.3. Find P(B | A) and P(A′ | B′).
Both: 0.3 × 0.4 = 0.12. Only A: 0.38. Only B: 0.28. None: 0.22.
P(B | A) = {0.12//0.5}
P(A′ | B′) = {0.22//0.6}
= 0.24 and 0.367
:::

As soon as the four areas are there, *every* question can be answered by reading.

**Independent?** Then the knowledge of B changes nothing: P(A | B) = P(A). Here it’s 0.3 instead of 0.5. So no.

## On a tree: the second branches

You’ve been doing it since GCSE without knowing it. The numbers on the second branches *are* conditional probabilities.

The interesting questions go **backwards**: you see the end of the tree, and you want to know how you got there.

::: From the end to the beginning
? Bag 1 has 3 toffees and 5 mints, bag 2 has 6 toffees and 2 mints. You take a bag without looking, and out of it a sweet. It’s a toffee. How likely is it that it was bag 2?
Bag 1 and toffee: {1/2} × {3/8} = {3/16}
Bag 2 and toffee: {1/2} × {6/8} = {6/16}
{6/16} out of {9/16}
= {2/3}
:::

The recipe is always the same: **the path you want ÷ all the paths that end there**.

::: Your spam filter
? 45% of all emails are spam. "Winner" appears in 8% of the spam, but only in 0.2% of the others. An email contains "winner". Is it spam?
Spam and "winner": 0.45 × 0.08 = 0.036
Not spam and "winner": 0.0011 (0.2% of 0.55)
{0.036//0.0371}
= 0.97
:::

A real filter does this with hundreds of words, one after the other, and learns from each email that you put in the spam folder.

## The clergyman from Tunbridge Wells

This calculation has a name: Bayes’ theorem. The Reverend Thomas Bayes was a minister in Tunbridge Wells, and he never published it. After his death in 1761 a friend, the Welshman Richard Price, found the paper among his things and sent it to the Royal Society. Today it’s in search engines, in medical research, and in the programs that look for missing ships.

The idea is simple, and good for life: **start with what you believe, and change it when you learn something. The more surprising the news, the more you change it.**

## A true story with a twist

In 1986 doctors in London compared two treatments for kidney stones.

| | Open surgery | Keyhole |
| small stones | {81/87} = 93% | {234/270} = 87% |
| large stones | {192/263} = 73% | {55/80} = 69% |
| **all** | {273/350} = 78% | {289/350} = 83% |

Look twice. For small stones surgery was better. For large stones surgery was better. But for *all together* keyhole was better?!

There’s no mistake in it. The doctors had given the difficult cases (the large stones) mostly to the surgeons. So surgery had the harder job, and that pulled its average down. It’s called **Simpson’s paradox**, after the British statistician Edward Simpson (who’d worked at Bletchley Park as a young man).

So if somebody tells you, "Hospital X has a lower success rate", ask: *given what kind of patients?*

## Be critical of the model

"State an assumption you’ve made." Good answers:

- that the draws are independent (Was the sweet put back?)
- that the probabilities stay the same (Does a player get tired?)
- that each bag, card or person is equally likely to be chosen

And then the more important half: *what would change* if it weren’t true? "If she gets nervous after a miss, P(second hit | first missed) is smaller, so the answer would be smaller, too."
