## From tree to theory

You can already draw trees and possibility diagrams. New in H2: you calculate with events A and B whose content you may not even know, and you have to **prove** statements such as "A and B are independent". And since many outcomes cannot be listed any more, counting itself becomes a topic.

## The addition rule

P(A ∪ B) = P(A) + P(B) − P(A ∩ B)

The middle is in both, so it would be counted twice.

::: Four regions
? P(A) = 0.55, P(B) = 0.4, P(A ∪ B) = 0.75. Fill the Venn diagram.
P(A ∩ B) = 0.55 + 0.4 − 0.75 = 0.2
only A: 0.35, only B: 0.2, outside: 0.25
= Check: 0.35 + 0.2 + 0.2 + 0.25 = 1
:::

Fill in all four regions right away. Then every following question is a matter of adding.

De Morgan with probabilities: P(A′ ∩ B′) = 1 − P(A ∪ B). "Neither nor" is the opposite of "at least one".

## Two ideas that everybody mixes up

| | Mutually exclusive | Independent |
| in words | cannot happen together | do not influence each other |
| test | P(A ∩ B) = 0 | P(A ∩ B) = P(A) × P(B) |
| rule | P(A ∪ B) = P(A) + P(B) | |

::: Can they be both?
? P(A) and P(B) are not 0. Show that A and B cannot be mutually exclusive and independent at the same time.
Mutually exclusive: P(A ∩ B) = 0
Independent: P(A ∩ B) = P(A)P(B), which is not 0
= Contradiction.
:::

It is also logical: if A excludes B, then A influences B in the strongest possible way.

::: Complements inherit independence
? A and B are independent. Prove that A and B′ are, too.
P(A ∩ B′) = P(A) − P(A ∩ B) = P(A) − P(A)P(B)
= P(A)(1 − P(B))
= P(A)P(B′)
:::

You cannot **see** independence in a Venn diagram. You have to calculate.

## Counting: permutations and combinations

- Order matters: {n!//(n − r)!} ways to put r out of n in a row
- Order does not matter: ⁿC_r = {n!//r!(n − r)!}

::: Restrictions
? 5 boys and 3 girls stand in a row at random. P(no two girls are next to each other)?
Place the boys: 5! There are 6 gaps. Put the girls into 3 different gaps: 6 × 5 × 4
5! × 120 ÷ 8! = 14 400 ÷ 40 320
= {5/14}
:::

::: Together
? P(the three girls stand together)?
Glue them to one block: 6 objects, 6!, and inside the block 3!
720 × 6 ÷ 40 320
= {3/28}
:::

"Together": block. "Separate": gaps. Note: "no two together" is not the opposite of "all three together".

::: Committee
? From 6 JC 1 and 4 JC 2 students a committee of 4 is chosen at random. P(at least one JC 2)?
P(none) = {⁶C₄//¹⁰C₄} = {15/210}
= {13/14}
:::

Around a round table there are (n − 1)! orders, since turning the table changes nothing. If the seats are numbered, it is n! again.

## Letters of a word

SINGAPORE has 9 different letters: 9! orders. TAMPINES has 8 different ones: 8!. But in WOODLANDS the O and the D appear twice: {9!//2!2!}. You divide because swapping two equal letters gives nothing new.

## Common mistakes

1. P(A ∪ B) = P(A) + P(B) used without a check
2. "Independent" claimed with words instead of numbers
3. ⁿC_r in the denominator, but ordered arrangements in the numerator. Both must count in the same way.

## Check yourself

1. P(A) = 0.6, P(B) = 0.5, independent. Find P(A ∪ B).
2. P(A) = 0.7 and P(B) = 0.6. Between which values does P(A ∩ B) lie?
3. In how many ways can 7 people sit at a round table if two of them must be neighbours?
4. A password consists of 4 different digits. P(they are in increasing order)?

*(1: 0.8. 2: 0.3 to 0.6. 3: 5! × 2 = 240. 4: {1/24})*
