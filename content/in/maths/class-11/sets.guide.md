## Is “the best batsmen of India” a set?

No. Ask five friends and you get five lists. NCERT opens the chapter with this test: a set is a **well-defined** collection, which means that for any object you can say *yes, it belongs* or *no, it does not*, and everyone gives the same answer.

| Collection | Set? | Reason |
| rivers of India | yes | a river either is one of them or is not |
| the most talented writers of India | no | “talented” is an opinion |
| solutions of x² − 5x + 6 = 0 | yes | it is &#123;2, 3&#125; |

Order and repetition do not count. The letters of SCHOOL give &#123;S, C, H, O, L&#125;, five elements, not six.

## Two signs that look alike: ∈ and ⊂

Take A = &#123;1, 2, &#123;3, 4&#125;, 5&#125;. This little set is an old favourite of examiners. It has **four** elements, and one of them is itself a set, like a tiffin box packed inside a school bag.

- &#123;3, 4&#125; ∈ A is true: the box is one of the things in the bag.
- &#123;3, 4&#125; ⊂ A is false: that would need 3 and 4 lying loose in the bag.
- &#123;&#123;3, 4&#125;&#125; ⊂ A is true: a small bag holding only the box.
- 1 ⊂ A is false. 1 is not a set. Write 1 ∈ A or &#123;1&#125; ⊂ A.

And φ? φ ⊂ A is always true, because φ has no element that could break the rule. But φ ∈ A is false here: φ is not written in the list. Keep φ, &#123;0&#125; and &#123;φ&#125; apart as well. The first has no elements; the other two have one each.

## Why there are 2ⁿ subsets

Do not learn it, build it. To make a subset of &#123;a, b, c&#125;, go to each element and ask: *in or out?* That is 2 choices for a, 2 for b, 2 for c.

!flow a: in or out ; b: in or out ; c: in or out ; 8 subsets | Each new element doubles the number of subsets

“Out, out, out” gives φ, and “in, in, in” gives the set itself. So n elements give 2^n subsets and 2^n − 1 **proper** subsets.

::: A question in reverse
? Two finite sets have m and n elements. The first has 56 more subsets than the second. Find m and n.
2^m − 2^n = 56
2^n (2^(m − n) − 1) = 8 × 7
A power of 2 times an odd number: 2^n = 8 and 2^(m − n) − 1 = 7
n = 3 and m − n = 3
= m = 6, n = 3
:::

Check: 64 − 8 = 56.

## Intervals: the shape of the bracket

Real numbers cannot be listed, so an interval is described by its ends. A round bracket leaves the end out; a square bracket keeps it.

| Set-builder form | Interval | On the number line |
| &#123;x : x ∈ R, −4 < x ≤ 6&#125; | (−4, 6] | open at −4, filled at 6 |
| &#123;x : x ∈ R, −12 < x < −10&#125; | (−12, −10) | open at both ends |
| &#123;x : x ∈ R, 3 ≤ x ≤ 4&#125; | [3, 4] | filled at both ends |

!ineq -6 8 > -4 | x > −4: the end point is left out

The **length** of all these intervals is b − a, whatever the brackets. And there is always a round bracket at ∞, for infinity is not a number that could be kept.

## Shading for De Morgan

(A ∪ B)′ = A′ ∩ B′ is easier in words: *not in (cricket or hockey)* means *not in cricket* **and** *not in hockey*. “Or” turns into “and” when “not” passes through it.

A proof by elements goes like this. Let x ∈ (A ∪ B)′. Then x is not in A ∪ B, so x ∉ A and x ∉ B, which says x ∈ A′ ∩ B′. Read the same lines from bottom to top and you have the other half. Two sets are equal only when **both** halves are shown.

::: Try it with numbers
? U = &#123;1, 2, …, 9&#125;, A = &#123;2, 4, 6, 8&#125;, B = &#123;2, 3, 5, 7&#125;. Verify the law.
A ∪ B = &#123;2, 3, 4, 5, 6, 7, 8&#125;
(A ∪ B)′ = &#123;1, 9&#125;
A′ = &#123;1, 3, 5, 7, 9&#125; and B′ = &#123;1, 4, 6, 8, 9&#125;
= A′ ∩ B′ = &#123;1, 9&#125; as well
:::

## Counting people: tea, coffee and the overlap

!draw 340 190 ; r 8 8 324 170 L 8 ; e 130 95 85 62 H ; e 212 95 85 62 Y ; e 171 95 44 46 W ; t 92 100 "tea only" 14 K ; t 256 100 "coffee only" 14 K ; t 171 100 "both" 14 K ; t 296 166 "neither" 14 K | Four regions: every person stands in exactly one

n(A) + n(B) counts the people in the middle twice. Subtract them once: n(A ∪ B) = n(A) + n(B) − n(A ∩ B).

::: A staffroom
? Of 40 teachers, 26 drink tea, 21 drink coffee and 5 drink neither. How many drink both?
Drinking at least one: 40 − 5 = 35
35 = 26 + 21 − both
both = 47 − 35
= 12
:::

*Only tea* is 26 − 12 = 14. The word “only” changes the region, so underline it.

In the CBSE curriculum for 2026–27 these word problems on two sets are listed for **formative** work: class tests and activities, not the summative paper. Do practise them all the same. JEE uses them, and so does the probability chapter, where P(A ∪ B) has just the same formula.

## Before the test

1. Can you write the same set in roster and set-builder form?
2. Can you name all 8 subsets of &#123;p, q, r&#125; without missing φ?
3. Do you check ∈ or ⊂ by asking “loose in the bag, or in a box?”
4. Do you draw the rectangle U before the circles?

**An activity for the lab record.** The NCERT lab manual has one on counting subsets: put 1, 2, 3 and then 4 coloured counters in a line, write “in” or “out” under each, and collect all the rows. The numbers 2, 4, 8, 16 appear in your own handwriting.
