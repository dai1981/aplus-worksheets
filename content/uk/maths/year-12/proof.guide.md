## The toolbox

| Method | Idea | When? |
| deduction | step by step from what you know | "Prove that … for all n" |
| exhaustion | go through *every* case | only a few cases |
| counterexample | one is enough | "Disprove" |
| contradiction | suppose it’s false, and see it collapse | "there’s no …", "irrational", "infinitely many" |

First decide which. Half of the marks are in choosing well.

## Little arrows

- P ⇒ Q: if P, then Q. "It’s a square ⇒ it has four right angles."
- P ⇐ Q: the other way.
- P ⇔ Q: both. "n is even ⇔ n² is even."

x = 3 ⇒ x² = 9 is true. But x² = 9 ⇒ x = 3 is false, because −3 is left out. When you *square* an equation, the arrow only points forwards. That’s why false solutions slip in, and why you have to test at the end.

## Deduction

::: With a square
? Prove that for all real a and b: a² + b² ≥ 2ab.
(a − b)² ≥ 0, since a square is never negative.
a² − 2ab + b² ≥ 0
= a² + b² ≥ 2ab ∎
:::

Note where we *started*: from something that’s certainly true. If you start with a² + b² ≥ 2ab and end with (a − b)² ≥ 0, you’ve done it backwards. Do that on rough paper. It shows you the way. Then write it out in the right direction.

::: A useful child
? Prove that x + {1//x} ≥ 2 for every positive x.
(x − 1)² ≥ 0, so x² + 1 ≥ 2x
Divide by x. It’s positive, so the sign stays.
= x + {1//x} ≥ 2 ∎
:::

"x is positive" was used! In a proof you have to say where. If a condition in the question has never been used, something is probably wrong.

## Exhaustion

::: Every remainder
? Prove that n² never leaves the remainder 2 when it’s divided by 3.
n = 3k: 9k², remainder 0
n = 3k + 1: 9k² + 6k + 1, remainder 1
n = 3k + 2: 9k² + 12k + 4 = 3(3k² + 4k + 1) + 1, remainder 1
= These are *all* the integers, so remainder 2 never happens ∎
:::

Is 1,000,001 a square? Its digits add up to 2, so the remainder is 2. Not a square. No calculator needed.

In 1976 the **four colour theorem** was proved by exhaustion: every map can be coloured with four colours so that neighbours are different. There were nearly 2,000 cases, and a computer needed over 1,000 hours. Many mathematicians were angry: can it be a proof if no human being can read it?

## Contradiction

The recipe:

1. "Assume that the opposite is true."
2. Calculate, carefully.
3. Find something impossible.
4. "This is a contradiction. So the assumption was false, and the statement is true."

::: √3
? Prove that √3 is irrational.
Assume √3 = {a//b}, with a and b integers without a common factor.
a² = 3b². So a² is a multiple of 3, and therefore a is (see above: otherwise the remainder would be 1). a = 3c.
9c² = 3b², so b² = 3c², and b is a multiple of 3 as well.
Then a and b have the common factor 3. Contradiction!
= √3 is irrational ∎
:::

Where does the same proof fail for √4? At "a² is a multiple of 4, so a is". a = 2 is a counterexample. Good: √4 *isn’t* irrational.

::: Euclid’s masterpiece
? Prove that there are infinitely many primes.
Assume there’s a last one. So the list is complete: p₁, p₂, …, pₙ.
Multiply all of them, and add 1. Call it N.
Divide N by any prime in the list: the remainder is always 1.
But N has *some* prime factor, and it isn’t in the list. Contradiction!
= There are infinitely many ∎
:::

2,300 years old, and still nobody has found a more beautiful one.

**Trap:** N itself needn’t be prime. 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30,031 = 59 × 509. But 59 and 509 are new.

::: Without letters
? Prove that there’s no largest even number.
Assume there is one: L. Then L + 2 is even, too, and larger.
= Contradiction ∎
:::

## The opposite of a sentence

You have to say it exactly.

| Statement | Its opposite |
| All swans are white | There’s *at least one* swan that isn’t white |
| There’s a largest prime | For every prime there’s a larger one |
| x > 5 | x ≤ 5 |
| a and b are both even | *at least one* is odd |

"No swan is white" would be wrong in the first line.

## The barber

In a village there’s a barber who shaves everybody who doesn’t shave himself, and only those. Does he shave himself? If he does, he doesn’t. If he doesn’t, he does. In 1901 Bertrand Russell found the same knot in the foundations of mathematics, just when his colleague Frege’s great book was at the printer’s. Frege added a sad note at the end. It took decades to rebuild the foundations. And in 1931 Kurt Gödel *proved* that in every such system there are true sentences that can’t be proved. A proof about proofs!
