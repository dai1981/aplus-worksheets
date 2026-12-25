## From dice to axioms

In Class 10 you divided favourable outcomes by all outcomes. That is fine as long as the outcomes are equally likely. A bent coin, tomorrow’s rain, a century by the opener: here it fails. In 1933 A. N. Kolmogorov said: let us not ask where the numbers come from. Let us only agree on the rules they must obey.

1. For every event E, P(E) ≥ 0.
2. For the whole sample space, P(S) = 1.
3. If E and F have nothing in common, P(E ∪ F) = P(E) + P(F).

Everything else in the chapter follows from these three lines.

## Which assignment is allowed?

A question type that surprises many: S = &#123;a, b, c&#125;, and you have to say which row is a valid probability.

| P(a), P(b), P(c) | Valid? | Why |
| 1/2, 1/4, 1/4 | yes | none negative, sum 1 |
| 1/3, 1/3, 1/3 | yes | the “fair” case, one of many |
| 0.7, 0.5, −0.2 | no | sum 1, but one is negative |
| 0.6, 0.3, 0.2 | no | sum 1.1 |

Being equally likely is **not** a condition.

## An event is a set

Once an event is a subset of S, the language of Chapter 1 does the rest.

| In words | In sets |
| not A | A′ |
| A or B (or both) | A ∪ B |
| A and B | A ∩ B |
| A but not B | A − B |
| neither A nor B | (A ∪ B)′ |

Take one die, A = “prime” = &#123;2, 3, 5&#125; and B = “odd” = &#123;1, 3, 5&#125;. Then A ∪ B = &#123;1, 2, 3, 5&#125;, A ∩ B = &#123;3, 5&#125;, A but not B = &#123;2&#125;.

**Mutually exclusive** means no common outcome. **Exhaustive** means together they cover S. These are different things: &#123;1, 2&#125; and &#123;5&#125; are exclusive but not exhaustive; &#123;1, 2, 3, 4&#125; and &#123;4, 5, 6&#125; are exhaustive but not exclusive. An event and its complement are both.

## Write S honestly

For two coins S = &#123;HH, HT, TH, TT&#125;. A student who writes “two heads, one head, no head” has three outcomes, but they are not equally likely, and 1/3 for “no head” is wrong. The great French mathematician D’Alembert fell into this very trap.

| Experiment | Size of S |
| n coins | 2ⁿ |
| two dice | 36 |
| 4 cards from a pack | ⁵²C₄ = 2,70,725 |
| a coin, then a die if it shows heads | 6 + 1 = 7, not equally likely |

::: Cards in the hand
? 7 cards are drawn from 52. What is the probability that they contain all four kings?
Total: ⁵²C₇
Favourable: ⁴C₄ × ⁴⁸C₃
= 1/7735
:::

Chapter 6 does the counting; this chapter only divides.

## The addition rule, proved

::: P(A ∪ B)
? Split A ∪ B into two parts without overlap: A and B − A
P(A ∪ B) = P(A) + P(B − A), by axiom 3
B itself is (A ∩ B) together with (B − A): P(B) = P(A ∩ B) + P(B − A)
P(B − A) = P(B) − P(A ∩ B)
= P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
:::

!draw 340 190 ; r 8 8 324 170 L 8 ; e 130 95 85 62 H ; e 212 95 85 62 Y ; e 171 95 44 46 W ; t 90 100 "0.03" 15 K ; t 252 100 "0.08" 15 K ; t 171 100 "0.02" 15 K ; t 292 164 "0.87" 15 K ; t 80 26 "Anil" 14 G ; t 262 26 "Ashima" 14 O | Probabilities written into the four regions; together they make 1

::: Two students and an examination
? P(Anil qualifies) = 0.05, P(Ashima qualifies) = 0.10, P(both) = 0.02
P(at least one) = 0.05 + 0.10 − 0.02 = 0.13
P(neither) = 1 − 0.13 = 0.87
P(only one) = 0.13 − 0.02
= 0.13, 0.87 and 0.11
:::

Fill the diagram from the inside outwards: first both, then “only”, last neither.

## “At least one” likes the back door

At least one head in four tosses: do not add four cases. Its opposite has a single outcome, TTTT. So 1 − 1/16 = 15/16.

At least one, not all, not the same: whenever the opposite is shorter, take it and subtract from 1. That is the rule P(A′) = 1 − P(A), and it comes from the axioms too, since A and A′ are exclusive and together make S.

## Reading a result critically

::: Is it possible?
? A friend claims P(A) = 0.5, P(B) = 0.7 and P(A ∩ B) = 0.6
A ∩ B is a part of A, so P(A ∩ B) cannot be more than P(A)
0.6 is more than 0.5
= Impossible, without any further calculation
:::

Check also that P(A ∪ B) is at least as great as the greater of the two, and never more than 1. Such a five-second look finds most slips.

In the 2026–27 curriculum, sample spaces as sets are practised formatively, while events, the axioms and the rules for “not”, “and”, “or” belong to the summative paper. In Class 12 comes the next question: how does a probability change when you already know something?

**A little research.** Two dice are thrown and the numbers added. Bet on a sum before throwing. Throw 72 times with your family and make a tally. Theory says that 7 comes about 12 times and 2 about twice. Why should a clever player never choose 2, though each of the 36 outcomes is equally likely?
