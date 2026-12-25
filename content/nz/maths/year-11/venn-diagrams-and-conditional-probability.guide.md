## "Most accidents happen close to home"

True. So is it dangerous close to home? No! Most *trips* happen close to home. You'd need to know how many accidents there are **per trip**.

Behind many statistics that sound frightening there's this question: *out of whom?* In this unit it gets a symbol: P(A **|** B), the probability of A *if you already know B*.

## Sort with circles

40 Year 11 students. 22 do kapa haka or another performing art (K), 17 play in a sports team (S), 9 do both.

Always begin in the **middle**:

| Region | Number |
| both, K ∩ S | 9 |
| only K | 22 − 9 = 13 |
| only S | 17 − 9 = 8 |
| neither | 40 − 30 = 10 |

!draw 360 200 ; r 5 10 350 180 #ffffff ; - 5,10 355,10 355,190 5,190 5,10 #2b2b2b 2 ; o 140 100 72 #dbeee0 ; o 220 100 72 #f6d8a8 ; f #cfd9a6 "M180 40.1A72 72 0 0 1 180 159.9A72 72 0 0 1 180 40.1Z" ; t 108 106 13 20 ; t 180 106 9 20 ; t 252 106 8 20 ; t 330 178 10 18 ; t 80 36 K 18 #1b7f4b ; t 280 36 S 18 #b36b00 | Each number belongs to exactly one region

If you simply write 22 in the left-hand circle, you've counted the nine twice. At the end add up all four: 13 + 9 + 8 + 10 = 40 ✓.

## Symbols

| | read | here |
| K ∩ S | K **and** S | 9 |
| K ∪ S | K **or** S (or both) | 30 |
| K′ | **not** K | 18 |
| (K ∪ S)′ | neither of them | 10 |
| n(K) | how many are in K | 22 |

n(K ∪ S) = n(K) + n(S) − n(K ∩ S): 22 + 17 − 9 = 30.

## If you already know …

::: Someone plays in a team. What's the probability that they also do kapa haka?
? "Someone plays in a team": only the 17 count now.
9 of those are in K as well.
= P(K | S) = {9/17}
:::

And the other way round? P(S | K) = {9/22}. **Not the same!** Nearly all mistakes in newspapers come from swapping those two. "90% of the people in intensive care were …" says nothing about how likely it is to get there.

In general: P(A | B) = {P(A ∩ B)//P(B)}. In words: the part divided by the *new* whole.

## Listen for the signal words

- "**Of** those who …", "**given that** …", "**if** a student …": the group gets smaller. Conditional.
- "A student is chosen. P(does both)": divided by all 40.

Underline the group that the question talks about before you write a denominator.

## Does one depend on the other?

K and S are independent if knowing S doesn't change anything: P(K | S) = P(K).

Here {9/17} is about 0.53, and {22/40} = 0.55. Nearly the same. Strictly speaking not independent, but with 40 people a difference like that may well be chance. That's a sentence with *insight*.

## In a two-way table

200 people on a ferry, seasick or not, with and without a tablet:

| | Sick | Fine | Total |
| Tablet | 6 | 74 | 80 |
| No tablet | 30 | 90 | 120 |
| Total | 36 | 164 | 200 |

P(sick | tablet) = {6/80} = 7.5%. P(sick | no tablet) = {30/120} = 25%. *Relative risk*: 25 ÷ 7.5, about 3.3. Without a tablet you're 3.3 times as likely to be sick.

And as an *absolute* number: 17.5 people fewer out of 100. Advertising says "reduces the risk by 70%!" (from 25 to 7.5). Both are right. Which of them somebody chooses tells you what they want.

Did the tablet cause it? Perhaps those who never get seasick bought none in the first place. You'd have to *draw lots* for who gets one.

## Three circles

Begin in the middle again, where all three overlap, then the areas with two, then those with one. Exactly the same, only with 8 regions.

## Try these

ξ = 50 people, 28 like Marmite, 20 like Vegemite, 8 like both.

1. How many like neither?
2. P(Marmite but not Vegemite)
3. P(Marmite | Vegemite)
4. Are the two independent?

*Answers: 10. {20/50} = 0.4. {8/20} = 0.4. No: P(M) = 0.56.*

## For families

Ask everyone in the wider family: Marmite? Vegemite? Draw the circles and find the odds. And collect a headline with "x% of all …" for a week. Always the same question: "Out of whom?" It turns off half of all the alarm in the news.
