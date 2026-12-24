## What do you get on average?

At the fall fair a wheel costs $2 a spin. It has 10 equal fields: 1 pays $10, 2 pay $3, 7 pay nothing. Do you play?

| Prize x | $10 | $3 | $0 |
| P(x) | 0.1 | 0.2 | 0.7 |
| x × P(x) | 1.00 | 0.60 | 0 |

Together $1.60. That's the **expected value**: E(X) = 1.60. You pay $2, so you lose 40 ¢ a game on average. Not each time! You'll never win exactly $1.60. But play 1000 times, and you'll be about $400 poorer. The fair knows that.

**E(X) = Σ x · P(x)**: value times probability, all added up.

## A distribution

A **probability distribution** lists all the values with their probabilities. Two rules: none is negative, all together make 1. A missing one? 1 minus the others.

::: Two dice, the bigger number
? X = the larger of the two. P(X = 6) = {11/36}, 5: {9/36}, 4: {7/36}, 3: {5/36}, 2: {3/36}, 1: {1/36}
{66 + 45 + 28 + 15 + 6 + 1//36} = {161/36}
= about 4.47
:::

An ordinary die has 3.5. You can't roll 3.5. Expected value is a *balance point*, not a forecast.

## Fair?

A game is **fair** if the expected *net gain* is 0. You can put the price into the values: +8, +1, −2. Or take it off at the end. But not both!

::: What would be fair?
? You win $12 with a probability of {1/8}. How much may a game cost?
12 × {1/8}
= $1.50
:::

## Special distributions

| Name | When | Expected value |
| uniform | all equally likely (a die) | the middle |
| binomial | n tries, success p each time, *independent* | np |
| hypergeometric | drawn *without* putting back | {ra//n} |

**Binomial:** P(x) = nCx · p^(x) · (1 − p)^(n − x)

::: Free throws
? Lena hits 70%. 5 throws. P(exactly 4)?
5C4 × 0.7⁴ × 0.3 = 5 × 0.2401 × 0.3
= about 0.360
:::

!draw 480 235 ; - 70,200 430,200 #2b2b2b 2.4 ; t 102 192 "<1%" 16 #2b2b2b ; t 102 222 "0" 18 #2b2b2b ; r 138 186.8 44 13.2 #dbefe2+#006633 0 ; t 160 178.8 "3%" 16 #2b2b2b ; t 160 222 "1" 18 #2b2b2b ; r 196 142.8 44 57.2 #dbefe2+#006633 0 ; t 218 134.8 "13%" 16 #2b2b2b ; t 218 222 "2" 18 #2b2b2b ; r 254 63.6 44 136.4 #dbefe2+#006633 0 ; t 276 55.6 "31%" 16 #2b2b2b ; t 276 222 "3" 18 #2b2b2b ; r 312 41.6 44 158.4 #fdf0dd+#d98a1f 0 ; t 334 33.6 "36%" 16 #2b2b2b ; t 334 222 "4" 18 #2b2b2b ; r 370 125.2 44 74.8 #dbefe2+#006633 0 ; t 392 117.2 "17%" 16 #2b2b2b ; t 392 222 "5" 18 #2b2b2b | Lena's hits out of 5 (across) and how likely they are. Expected: 5 × 0.7 = 3.5.

Forgetting the 5 is the typical mistake: 0.7⁴ × 0.3 is only *one* order, the miss at the end. There are 5 places for it.

**Hypergeometric:** 5 students out of 12, 7 of them girls. P(3 girls) = {7C3 × 5C2//12C5} = {350/792}, about 44%. Expected: 5 × {7/12}, about 2.9. How do you recognize it? "Without replacement," "a committee," "cards dealt." The probability changes each time you draw.

::: At least one
? 20% of seeds don't sprout. You plant 6. P(at least one fails)?
1 − 0.8⁶ = 1 − 0.262
= about 74%
:::

## Is the warranty worth it?

A laptop costs $900. The extra warranty is $120. 5% break in that time, and a repair costs $500 on average. Expected cost without: 0.05 × 500 = $25. You'd pay $120 for something that's worth $25.

But then why does anyone buy insurance for a house? Because 1 in 1000 can't be borne if it hits *you*. Expected value isn't everything. If you can afford the bad case, save the money. If not, insure.

## Invent a stand for your school fair

Make a game with dice, cards or a wheel. It should bring in about 30 ¢ a round *for charity*, but still look attractive. Calculate E(X). Play it 100 times with your family (with buttons). How close do you get? What do people like more: many small prizes or one big one, with the same expected value?

## For the course

MDM4U compares *theoretical* distributions with experiments and simulations, and asks for the connection between np and the general formula. Before any calculation, ask three questions: Is it put back? Do I stop at a fixed number? Are there only two results? The answers tell you which distribution it is.
