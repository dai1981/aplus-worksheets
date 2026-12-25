## New information makes the world smaller

Two coins are tossed. The chance of two heads is 1/4. Now somebody peeps and says, “At least one is a head.” TT has gone; three cases are left, HH, HT, TH. The chance is now 1/3. If he had said, “The *first* is a head”, only HH and HT would remain, and it would be 1/2.

Nothing has happened to the coins. Your sample space has shrunk. That is **conditional probability**:

P(E|F) = P(E ∩ F)/P(F), for P(F) ≠ 0

Read the bar as “given that”. P(E|F) and P(F|E) are different questions: nearly every member of the Lok Sabha owns a phone, but few phone owners are members of the Lok Sabha.

## Multiplying along a path

Turn the definition over: P(E ∩ F) = P(E) × P(F|E).

::: Two laddoos from the box
? 5 besan and 3 coconut. You take two, one after the other, without looking. Both besan?
First: 5/8
Second, given the first: 4/7
5/8 × 4/7 = 20/56
= 5/14
:::

If you put the first one back, the second factor is 5/8 again. The words “with replacement” change one number and the whole answer.

## Independent is not the same as exclusive

E and F are **independent** if one tells you nothing about the other: P(E ∩ F) = P(E) × P(F). Do not guess; test.

::: One die: E = even, F = more than 4, G = at most 3
? P(E) = 1/2, P(F) = 1/3, P(G) = 1/2
E ∩ F = &#123;6&#125;: 1/6, and 1/2 × 1/3 = 1/6
E ∩ G = &#123;2&#125;: 1/6, but 1/2 × 1/2 = 1/4
= E, F independent; E, G not
:::

| | Mutually exclusive | Independent |
| P(E ∩ F) | 0 | P(E) P(F) |
| If E happens | F cannot | F as likely as before |

Exclusive events of positive probability are therefore *never* independent: the news that one occurred tells you a great deal about the other.

::: At least one solves it
? Three friends solve a problem independently with chances 1/2, 1/3, 1/4
All three fail: 1/2 × 2/3 × 3/4 = 1/4
= 1 − 1/4 = 3/4
:::

“At least one” almost always means: one minus none.

## Total probability: all the paths

Split the world into cases E₁, E₂, … that exclude each other and cover everything. Then add the paths that lead to A.

::: Late in the monsoon
? It rains on 30% of the mornings. The bus is late on 60% of rainy mornings and on 10% of dry ones. How often is it late?
Rain and late: 0.3 × 0.6 = 0.18
Dry and late: 0.7 × 0.1 = 0.07
= 0.18 + 0.07 = 0.25
:::

!draw 340 200 ; - 30,100 130,50 K 2 ; - 30,100 130,150 K 2 ; - 150,50 250,25 O 3 ; - 150,50 250,75 S 2 ; - 150,150 250,125 O 3 ; - 150,150 250,175 S 2 ; t 70 60 "0.3" 13 K ; t 70 146 "0.7" 13 K ; t 140 40 "rain" 13 G ; t 140 172 "dry" 13 G ; t 200 26 "0.6" 13 O ; t 200 80 "0.4" 13 S ; t 200 126 "0.1" 13 O ; t 200 182 "0.9" 13 S ; t 290 29 "late: 0.18" 13 O ; t 285 79 "in time" 13 S ; t 290 129 "late: 0.07" 13 O ; t 285 179 "in time" 13 S | Multiply along a path, add the paths that end in “late”

## Bayes: walking backwards

You sit indoors without a window and hear that the bus was late. Did it rain? The two orange paths are now the whole world:

P(rain | late) = 0.18/0.25 = 0.72

That is Bayes’ theorem: **the path in question divided by all paths with the same result.** Before the news 30%, after it 72%. The first is called the *prior*, the second the *posterior* probability.

## A test that is 96% right, and yet …

::: A rare illness
? 1 in 200 people has it. The test finds 96% of the ill, and gives a false alarm for 2% of the healthy. You test positive. How likely are you to be ill?
Think of 10,000 people: 50 ill, 9950 healthy
Ill and positive: 48
Healthy and positive: 2% of 9950 = 199
48/(48 + 199) = 48/247
= About 19%
:::

Four out of five positives are healthy, because the healthy are so many. For this reason doctors confirm with a second test. Counting people instead of multiplying decimals gives the same answer and is easier to believe.

## Writing it well

This unit has 8 marks in 2026–27: conditional probability, multiplication theorem, independence, total probability, Bayes. (Distributions with mean and variance are no longer listed.)

!flow name the events ; write what is given ; which way: forward or back? ; put in and simplify | Naming the events in words earns the first mark

If the question asks “what fraction are …” go forwards. If it begins “it is found to be …; what is the probability that it came from …”, go backwards with Bayes.

**A kitchen experiment.** Two boxes: one with 3 red and 1 blue button, one with 1 red and 3 blue. Let a friend choose a box by a coin and draw one button. You see only the colour and guess the box. By Bayes, how often should you be right if you guess wisely? Do 40 rounds and compare with 3/4.
