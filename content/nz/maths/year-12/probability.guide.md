## Two pairs of socks in the dark

There are 6 black and 4 white socks in the drawer. The power's out. You take two. What's the probability that they match?

A tree: BB = {6/10} × {5/9} = {30/90}. WW = {4/10} × {3/9} = {12/90}. Together {42/90} = {7/15}. Less than half! And if you take **three**? Then it's 100%: with two colours, among three there are always two the same. Sometimes thinking is better than calculating.

## Three pictures, choose the right one

| It says | Draw |
| first …, then … | a tree |
| both / neither / only | a table or a Venn diagram |
| percentages of a group that's split up again | a table with 1000 people |

The Level 2 external *Apply probability methods in solving problems* has trees, tables, risk and the normal distribution. The first picture often decides about the whole question.

## And, or, not

- **and**, along the branches: times. P(A ∩ B) = P(A) × P(B | A)
- **or**, different branches: plus. P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
- **not**: 1 − P(A)

::: A flight and a ferry
? The plane's late with a probability of 0.2, the ferry with 0.1. Independent of each other. P(at least one late)?
Both on time: 0.8 × 0.9 = 0.72
= 1 − 0.72 = 0.28
:::

But are they independent? In a southerly storm both are late. Then 0.28 is wrong. *That* sentence is worth marks: always question the assumption.

## Exclusive isn't independent

- *Mutually exclusive*: they can't both happen. P(A ∩ B) = 0.
- *Independent*: one doesn't influence the other. P(A ∩ B) = P(A) × P(B).

If two events exclude each other, they're as *dependent* as can be. If one happens, the other certainly doesn't.

::: Test for independence
? P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8
P(A ∩ B) = 0.6 + 0.5 − 0.8 = 0.3
P(A) × P(B) = 0.3 ✓
= independent
:::

## A thousand people

*2% of all parcels are damaged. A scanner finds 90% of the damaged ones, but it also beeps for 5% of the good ones. It beeps. Is the parcel damaged?*

| | Beeps | Quiet | |
| damaged | 18 | 2 | 20 |
| fine | 49 | 931 | 980 |
| | 67 | 933 | 1000 |

{18/67} = **27%**. So nearly three out of four alarms are false. Not because the scanner is bad, but because there are so many good parcels. Whoever draws the table sees it immediately.

## Risk

Two groups, two percentages, two ways to compare them.

- *Absolute risk*: 18 out of 20 against 49 out of 980: 90% and 5%.
- *Relative risk*: 90 ÷ 5 = 18 times.

"Doubles your risk!" sounds terrible. From 1 in 100 000 to 2 in 100 000? Then you can sleep in peace. Always ask for the starting number.

## Simulate it

Sometimes the calculation's too difficult. *How many cereal packets do you have to buy until you've got all 6 cards?* Throw a die until each number's come up, and count. Do it 30 times, take the mean. It'll be around 14 to 15. (Exactly: 6 × (1 + {1/2} + {1/3} + {1/4} + {1/5} + {1/6}) = 14.7.)

For the internal on simulation: describe the *tool* (die, random numbers), what *one* trial is, how many trials, and what you're noting down. Without those four nobody can repeat it.

## With replacement or without?

Two cards from a pack, both hearts? Put back: {13/52} × {13/52} = {1/16} = 0.0625. Without: {13/52} × {12/51} = {1/17}, about 0.059. With 5 million New Zealanders instead of 52 cards you don't notice any difference. That's why in surveys people calculate *with* replacement, although nobody's asked twice.

## Try these

1. P(A) = 0.7, P(B) = 0.4, P(A ∩ B) = 0.25. P(A ∪ B)? Neither?
2. Bag: 5 red, 3 blue. Two without putting back. P(different colours)?
3. A test with 5 true/false questions. P(at least one right by guessing)?
4. Are the A and B in question 1 independent?

*Answers: 0.85, 0.15. {30/56} = {15/28}. {31/32}. No, 0.28 ≠ 0.25.*

## For families

Do the sock experiment. Really in the dark. Ten socks, two out, note it, put them back, 30 times. The result will be somewhere near 14 matching pairs. And discuss the news with "How many out of 1000?" instead of percentages. It makes everyone cleverer, not only those doing Year 12.
