## Two people with one birthday

There are 23 people at a training session. What are the chances that two of them share a birthday? Most people say about 6%. The true figure is just over **50%**.

Our mistake is to think “someone with *my* birthday”. But any pair will do, and 23 people make 253 pairs.

::: Go round the back
? How likely is it that all 23 birthdays are different?
The first person can have any day. The second must avoid 1 day: {364/365}
The third must avoid 2: {363/365}. Go on like that for 22 people, and multiply.
The product is about 0.493.
= At least one shared birthday: 1 − 0.493, about 0.507
:::

“At least one” is nearly always quicker as 1 minus “none”. Try it on your own class, or on the two teams and the referee at a soccer match.

## Two rules, two questions

| Question to ask | Rule |
| Is it A **or** B? | P(A or B) = P(A) + P(B) − P(A and B) |
| Is it A **and then** B? | P(A and B) = P(A) × P(B given A) |

In the first rule you take away the overlap because it was counted twice. In the second you must use the chance of B **after A has happened**. If B does not care about A, the two are independent, and you can multiply the plain chances.

::: No replacement
? A bag has 5 red and 3 green sweets. You eat two. What is the chance that they have different colours?
Red then green: {5/8} × {3/7} = {15/56}
Green then red: {3/8} × {5/7} = {15/56}
= {30/56}, or {15/28}
:::

Two mistakes are waiting here: leaving the 8 on the bottom for the second sweet, and counting only one of the two orders.

## The test that is “90% accurate”

One person in a hundred has a certain condition. A test finds it in 90% of those who have it. In 5% of healthy people it gives a false alarm. Your test is positive. How worried should you be?

Do not reach for a formula. Imagine 2,000 people.

| | Has it | Healthy | Total |
| Test positive | 18 | 99 | 117 |
| Test negative | 2 | 1,881 | 1,883 |
| Total | 20 | 1,980 | 2,000 |

::: Given that…
? Find P(has it | positive).
“Given positive” means: look only at the 117.
= {18/117}, about 15%
:::

Only 15%! There are so many healthy people that even a small share of false alarms outnumbers the true ones. That is why doctors do a second test.

And notice: P(positive | has it) is 90%, and P(has it | positive) is 15%. **P(A | B) and P(B | A) are different things.** All cows are animals; most animals are not cows. At Higher Level the course says expressly that you should be able to show this.

## Independent or not?

There is one test: is P(A and B) equal to P(A) × P(B)? Work out both sides and compare. “They have nothing to do with each other” earns no marks.

In the table: P(positive and has it) is 0.009. The product {117/2000} × 0.01 is about 0.0006. Not equal, so not independent. A good thing too, or the test would be useless.

Independent is not the same as **mutually exclusive**. If two events cannot happen together, then one of them tells you a great deal about the other.

## What is it worth?

::: A fair game?
? You pay €2 and throw two dice. A double wins €10. Is it worth playing?
P(double) = {6/36} = {1/6}
Expected winnings: €10 × {1/6}, about €1.67
= You lose about 33 cent a game on average
:::

You can never lose exactly 33 cent. An expected value is what the average comes to after very many games. Insurers and casinos live on that difference.

## Check yourself

1. P(A) = 0.5, P(B) = 0.4 and P(A or B) = 0.7. Are A and B independent?
2. Three cards are dealt from a pack. Find the probability that all are hearts.
3. In the table, what is the probability that someone with a negative test has the condition after all?

*Answers: 1. P(A and B) = 0.2, which is 0.5 × 0.4, so yes. 2. 13 × 12 × 11 over 52 × 51 × 50, about 0.013. 3. 2 out of 1,883, about 0.1%.*
