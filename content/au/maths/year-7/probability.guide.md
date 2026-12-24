## From "probably" to a number

In everyday life we say "maybe", "almost certainly", "no chance". Everyone means something different by these words. Mathematicians give them a number from 0 to 1.

!scale 0:0 a_six:17 0.5:50 0.8:80 1:100 | 0 is impossible and 1 is certain. Heads is exactly in the middle.

0.3, {3/10} and 30% are the same probability. But a ratio such as 3 : 7 isn't a probability. And if you calculate more than 1 or a negative number, something has definitely gone wrong.

## The sample space

Before you calculate, list *everything* that can happen. That's the **sample space**. It's written in curly brackets.

- a coin: &#123;H, T&#125;
- a die: &#123;1, 2, 3, 4, 5, 6&#125;
- a letter from the word MATHS: &#123;M, A, T, H, S&#125;

What you're interested in is called an **event**: "an even number" is &#123;2, 4, 6&#125;.

If all outcomes are *equally likely*, then

**P(event) = {favourable outcomes//all outcomes}**

::: Card from the word WOOLLOOMOOLOO
? Every letter of this Sydney suburb is on a card. You draw one. What's P(O)?
W, O, O, L, L, O, O, M, O, O, L, O, O: 13 cards
O occurs 8 times.
= {8/13}, about 62%
:::

## Equally likely?

"Tomorrow the sun will either rise or it won't. That's 2 outcomes, so 50%." Obviously nonsense! The formula only works if each outcome has the same chance.

!spin 1r 1b 2y / 1r 1b 1y | Both have three colours. Only on the right does each one have a chance of {1/3}.

On the left, yellow has half the circle: P(yellow) = {2/4}. So count *equal pieces*, not colours.

A drawing pin that you throw lands with the point up or on its side. That's two outcomes, but who says that they're equally likely? You can't find that out by thinking. You have to try.

## Not

An event and its opposite make up everything. **P(not A) = 1 − P(A).**

::: Quicker the other way round
? You roll a 20-sided die. What's P(more than 2)?
Counting 3, 4, 5 … 20 takes too long.
Not more than 2: 1 and 2, so {2/20} = {1/10}
1 − {1/10}
= {9/10}
:::

::: Three colours
? P(red) = 0.35 and P(blue) = 0.4. The rest is green. What's P(green)?
1 − 0.35 − 0.4
= 0.25
:::

It's also a check: do all the probabilities together make 1?

## Going backwards

::: How many are blue?
? A bag has 6 red marbles and some blue ones. P(red) = {1/4}. How many are blue?
6 marbles are a quarter. So there are 24 altogether.
24 − 6
= 18
:::

The usual mistake is 24, because the 6 red ones are left in.

## What will happen? And what did happen?

**Expected number** = probability × number of attempts. In 300 rolls you expect about {1/6} × 300 = 50 sixes.

*About!* If you really do it, you'll perhaps get 44 or 57. Exactly 50 would even be a bit of a coincidence. "Expected" isn't a promise.

**Relative frequency** = {how often it happened//how many attempts}. It comes from an experiment.

::: The drawing pin
? In 80 throws, a pin landed point up 52 times. What's the relative frequency? How many would you expect in 500 throws?
52 ÷ 80 = 0.65
0.65 × 500 = 325
= 0.65, and about 325
:::

The more attempts you make, the closer the relative frequency usually gets to the true probability.

!trend 0 0.1 0.8 10:0.7 20:0.4 50:0.56 100:0.47 200:0.52 500:0.49 | Relative frequency of heads: it might look like this. A lot of wobbling at first, and then it settles near 0.5.

After 10 throws, 7 heads mean nothing. After 1000 throws, 700 heads would be a very good reason to have a close look at the coin.

## The coin has no memory

Five heads in a row. Is it tails' turn now? No. The coin doesn't know what happened before. The next throw is 0.5 again, just like every one before it.

But how can it even out, then? Not by catching up, but by *drowning* it. After 5 extra heads, 10 throws look odd. In 1000 further throws, the 5 hardly show any more.

This mistake has a name: the **gambler's fallacy**. People have lost whole fortunes with it. Poker machines are built so that, over a long time, players lose. No strategy and no "it must come soon" changes anything about that.

## What does "30% chance of rain" mean?

Not that it will rain for 30% of the day. And if it does rain, the forecast wasn't wrong! It means: on days with a forecast like this, it rains on about 3 out of 10. You can test it. Write down the forecast every evening for a month, and whether it rained. Take all the days that had 20% to 40%. On how many of them did you need an umbrella?

## Test your friends

Ask 20 people to choose a number from 1 to 10 *quickly*. If it were pure chance, each one would come about twice. Draw a dot plot of the results. Is it even? With many groups, 7 turns out to be surprisingly popular. People are bad dice. That's why we need real ones.

## For parents and carers

Board games offer a lot of opportunities: "What do you need to land there? How likely is that?" And if your child is interested in sports betting or loot boxes in games, talk about the numbers behind them. "The company has worked out the probabilities, and in its own favour" is an important lesson, and it fits perfectly into this unit.
