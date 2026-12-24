## Knowing changes everything

What's the chance that somebody in Australia was born in Tasmania? Small, about one in fifty. And *if you know* that they go to school in Launceston? All of a sudden it's large. Nothing's changed about the person. Only what you *know* has.

That's **conditional probability**: the probability of A, *given that* B is true. You write **P(A | B)**, and read the stroke as "given".

## Throw the rest away

You don't need a formula. The new information makes the world smaller: cross out everybody that doesn't fit, and count what's left.

80 Year 10 students were asked about two things.

| | Surfs | Doesn't surf | Total |
| Has a job | 14 | 26 | 40 |
| No job | 11 | 29 | 40 |
| Total | 25 | 55 | 80 |

::: Which total?
? One student is chosen. a) What's P(surfs)? b) What's P(surfs | has a job)? c) What's P(has a job | surfs)?
a) All 80: {25/80}
b) Only the row with a job: {14/40}
c) Only the column of surfers: {14/25}
= 31%, 35% and 56%
:::

The 14 is on top in both b) and c). It's the *denominator* that decides. The word after "given" (or "of the …", or "if …") tells you which total you need.

That gives you the formula: **P(A | B) = {P(A ∩ B)//P(B)}**. Out of the B part, how much is also A?

## The same thing as a Venn diagram

!draw 420 210 ; r 6 6 408 196 #ffffff+K ; o 160 104 78 #dbeee2+G ; o 252 104 78 #fbe7c8+O ; f #cfd8b0+K "M206 41A78 78 0 0 1 206 167A78 78 0 0 1 206 41Z" ; t 122 110 "26" 20 K ; t 206 110 "14" 20 K ; t 292 110 "11" 20 K ; t 378 190 "29" 20 K ; t 70 34 "Job" 16 G ; t 350 34 "Surfs" 16 O | The four numbers from the table

Always start in the **middle** when you fill it in, with the ones who do both. "25 surf" includes those 14, so only 11 are left for the outer part.

| Symbols | In words | Here |
| A ∩ B | both | 14 |
| A ∪ B | at least one of them | 51 |
| A′ | not A | 40 |
| (A ∪ B)′ | neither | 29 |

::: If the middle's missing
? 32 students: 19 play an instrument, 15 do a sport, 5 do neither. How many do both?
At least one: 32 − 5 = 27
19 + 15 = 34, but that counts the both-people twice
34 − 27
= 7
:::

## The swapped question

P(surfs | job) = 35% and P(job | surfs) = 56%. That's **not** the same! It's easiest to notice with an extreme example: if something's a kangaroo, it has a tail (100%). If something has a tail, is it a kangaroo? Hardly ever.

Mixing these up causes real harm, in hospitals and in courts. Look at this.

## The test is positive. Now what?

A disease affects 1% of people. A test finds 90% of those who have it. But 5% of healthy people get a positive result by mistake. Someone tests positive. How likely is it that they're ill?

Most people say 90%. Imagine 1000 people instead.

| | Positive | Negative | Total |
| Ill | 9 | 1 | 10 |
| Healthy | 50 | 940 | 990 |
| Total | 59 | 941 | 1000 |

(5% of 990 is 49.5, so about 50.)

::: Given a positive test
? What's P(ill | positive)?
9 of 59
= about 15%
:::

Only 15%! There are so many healthy people that even a small share of false alarms outnumbers the real cases. That's why doctors do a *second* test. This isn't a trick. It's how real screening programs work, and even many doctors get it wrong if they don't draw up a table.

## Does it matter at all?

If P(A | B) is the same as P(A), then knowing B is no help. A and B are **independent**.

::: Check
? Are "surfs" and "has a job" independent for our 80 students?
P(surfs) = 0.3125, P(surfs | job) = 0.35
= Not the same, so not quite independent. But the difference is small: 14 instead of 12.5 would be expected.
:::

Don't confuse *independent* with *mutually exclusive*. Mutually exclusive means that they can't happen together. Then knowing one tells you a great deal about the other: it didn't happen! So those are as dependent as you can get.

## Words

| You read … | You take … |
| of the surfers, how many … | only the surfers |
| if a student has a job, … | only those with a job |
| knowing that it's red … | only the red ones |
| surfs **and** has a job | all 80 |

## Three doors

A game show has three doors, with a car behind one and goats behind the other two. You choose a door. The host, who knows where the car is, opens *another* one with a goat behind it. Now you may swap. Should you?

Play it with three cards, 30 times always staying and 30 times always swapping. You'll find: swapping wins about twice as often! Your first choice is right in {1/3} of the games. In the other {2/3}, the host has to show you the only goat that's left, and the car's behind the last door. When this was printed in a magazine in 1990, thousands of people wrote in to complain, and there were professors of mathematics among them. The magazine was right.

## For parents and carers

Any time you hear a percentage, ask, "Per cent *of what*?" "80% of accidents happen close to home." Does that make home dangerous? Or is it because you mostly drive close to home? Your child has now got the words for what's wrong with it.
