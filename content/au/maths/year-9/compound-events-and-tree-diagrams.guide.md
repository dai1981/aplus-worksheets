## Two things happen

One coin is easy. But two coins? Someone says, "There are three possibilities: two heads, one of each, two tails. So each has a chance of {1/3}." Try it 40 times. "One of each" comes up about 20 times, not 13. Why?

Because "one of each" can happen in *two* ways: first heads, then tails, or the other way round. There are four equally likely outcomes: HH, HT, TH, TT. If you want to calculate probabilities, first make a list in which everything's **equally likely**.

## Table or tree?

For exactly two steps, a **table** is great. For three or more, or if the chances differ, draw a **tree**.

::: Two dice in a table
? You roll two dice and take the *larger* number. What's the chance that it's a 4?
In the 6 × 6 table: (4, 1), (4, 2), (4, 3), (4, 4), (3, 4), (2, 4), (1, 4)
7 of 36
= {7/36}
:::

Continue it: 1 for a 1, 3 for a 2, 5 for a 3, 7 for a 4 … The odd numbers! And the 6 is at {11/36}.

## How a tree works

A bag holds 3 red and 5 blue marbles. You take one, look at it, and **put it back**. Then you take another one.

!ptree R:3/8 B:5/8 ; R:3/8 B:5/8 ; R:3/8 B:5/8 | With replacement: the second set of branches is the same as the first.

**Along the branches: multiply.** {3/8} of all tries begin with red. Of *these*, {3/8} go on to red. A part of a part: {3/8} × {3/8} = {9/64}.

**Different paths: add.** Red then blue: {15/64}. Blue then red: {15/64}. So "one of each" is {30/64} = {15/32}.

Two checks: the branches from one point always add up to 1. And all the ends together do as well: {9/64} + {15/64} + {15/64} + {25/64} = {64/64}. If they don't, look for the mistake there.

## Without putting it back

Now you keep the first marble. There are only 7 left in the bag, and *which* 7 depends on what you've got.

!ptree R:3/8 B:5/8 ; R:2/7 B:5/7 ; R:3/7 B:4/7 | Without replacement: after red there are only 2 reds among 7 marbles.

::: Compare
? What's the chance of two reds now?
{3/8} × {2/7} = {6/56}
= {3/28}, about 10.7% (with replacement it was 14.1%)
:::

::: Two of the same colour
? And two of the same colour?
Red, red: {6/56}. Blue, blue: {5/8} × {4/7} = {20/56}
{6/56} + {20/56} = {26/56}
= {13/28}
:::

Look for words that give it away: *eats, keeps, chooses two people, takes both at once* all mean without replacement. Taking two at the same time is the same as taking one after the other without looking. You can't pick the same person twice for a team.

## "At least one"

You roll a die 4 times. What's the chance of at least one six? You could add up one six, two sixes, three, four. That's a lot of paths. Look at the opposite instead: there's only one path with *no* six.

::: The opposite
? P(at least one six in 4 rolls)
No six: ({5/6})^4 = 0.4822…
1 − 0.4822
= about 0.518
:::

A little over half! In the 1650s a French gambler made money with exactly this bet. Then he tried it with two dice, 24 rolls and a double six. He thought it'd be just as good. Work it out: 1 − ({35/36})^24. He lost. His letters to the mathematicians helped to start the whole theory of probability.

## Does one change the other?

Two events are **independent** if one doesn't tell you anything about the other: coin and die, or two draws *with* replacement. The coin doesn't remember. After five heads, the next toss is still 50 : 50.

Without replacement, they're **dependent**. And so are rain and "the bus is late".

::: Rain and the bus
? It rains on {1/4} of all days. When it rains, the bus is late on {3/5} of days, otherwise on {1/10}. How often is it late?
Rain and late: {1/4} × {3/5} = {3/20}
Dry and late: {3/4} × {1/10} = {3/40}
{6/40} + {3/40}
= {9/40}, or 22.5%
:::

Now the other way round: it's late today. Did it rain? Of 40 days it's late on 9, and on 6 of these it rained. So {6/9} = {2/3}. You can answer that without any formula if you imagine 40 days.

## Add or multiply?

| Words | What to do |
| first … **and** then … | multiply along the path |
| this path **or** that one | add |
| at least one | 1 minus "none" |

A quick sense check: "and" makes it smaller, because more has to go right. "Or" makes it larger. And nothing's ever larger than 1.

## Is this game fair?

You need two red cards and two black ones. Shuffle and take two without looking. Same colour: you win. Different colours: your partner wins. Sounds fair. Play it 30 times!

Then draw the tree. The second card has to match the first, but only 1 of the 3 that are left does. So how good are your chances? How many reds and blacks do you have to use to make the game *exactly* fair? (Try 1 and 3. Then 3 and 6. Do you see where these numbers come from?)

## For parents and carers

"What are the chances?" can be made more precise. Two traffic lights on the way to school: each is red about half of the time. How likely is it that both are green? How likely is it that at least one is red? Guess, count for two weeks, and compare. (Are they really independent, or are they switched so that you get a green wave?)
