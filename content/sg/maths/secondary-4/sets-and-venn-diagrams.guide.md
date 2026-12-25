## One word of grammar for all of mathematics

A set is a collection for which it is **clear** who belongs to it. "The MRT stations on the Circle Line" is a set. "The nice MRT stations" is not. That is all. But with a few signs you can say things in one line which would need three in English.

| Sign | Say |
| x ∈ A | x is an element of A |
| x ∉ A | x is not an element of A |
| n(A) | number of elements in A |
| ∅ or &#123; &#125; | the empty set |
| ξ | the universal set: everything we are talking about |
| A′ | complement: everything in ξ that is not in A |
| A ⊆ B | A is a subset of B |
| A ∩ B | intersection: in A **and** in B |
| A ∪ B | union: in A **or** in B or in both |

∩ looks like an n (a**n**d), ∪ like a cup that collects everything.

## Element or subset?

Let A = &#123;2, 4, 6&#125;. Then 2 ∈ A, but &#123;2&#125; ⊆ A. The number 2 is a thing, &#123;2&#125; is a box with one thing in it. ∅ is a subset of every set, and A is a subset of itself. &#123;0&#125; is not empty: there is a 0 inside.

::: Read set-builder notation
? List A = &#123;x : x is an integer, 1 < x^2 ≤ 16&#125;.
x^2 can be 4, 9 or 16.
Do not forget the negative ones.
= &#123;−4, −3, −2, 2, 3, 4&#125;
:::

The colon is read "such that".

## The four regions

!draw 340 190 ; r 14 12 312 166 #ffffff 0 ; o 136 96 62 #cfe8c9 ; c K 2.5 "M142,96 A62,62 0 1 0 266,96 A62,62 0 1 0 142,96" ; t 30 32 "ξ" 17 ; t 88 48 "A" 17 ; t 250 48 "B" 17 ; t 106 100 "A ∩ B′" 13 ; t 170 100 "A ∩ B" 13 ; t 232 100 "A′ ∩ B" 13 ; t 60 166 "(A ∪ B)′" 13 | Two sets cut the universal set into four regions.

**How to shade** A′ ∪ B, for example: go through the four regions and ask each one: "Are you in A′ or in B?" The left one no, the other three yes. This questioning never fails, even with long expressions.

::: Translate a picture
? Only the middle and the outside are shaded. Write it in set notation.
Middle: A ∩ B. Outside: (A ∪ B)′
= (A ∩ B) ∪ (A ∪ B)′
:::

## De Morgan, checked

(A ∪ B)′ = A′ ∩ B′. In words: "not (tea or coffee)" means "no tea **and** no coffee". Shade both sides and you see the same region. Likewise (A ∩ B)′ = A′ ∪ B′.

## Counting

If you add n(A) and n(B), the middle is counted twice. So

n(A ∪ B) = n(A) + n(B) − n(A ∩ B)

::: Start in the middle
? In a class of 40, 25 take Physics, 22 take Biology and 5 take neither. How many take both?
In at least one: 40 − 5 = 35
25 + 22 − 35
= 12
:::

::: The middle is x
? 60 people at a hawker centre: 38 ordered satay, 30 ordered laksa. The number who ordered neither is half the number who ordered both. How many ordered both?
Both x, neither {x//2}
38 + 30 − x + {x//2} = 60
{x//2} = 8
= 16
:::

## Greatest and least

::: Without knowing the overlap
? n(ξ) = 30, n(A) = 18, n(B) = 21. Find the greatest and the smallest value of n(A ∩ B).
Greatest: A lies completely in B, so 18
Smallest: they spread out as far as possible. 18 + 21 − 30 = 9
= 18 and 9
:::

Imagine two carpets in a room of 30 m². They must overlap by at least 9 m².

## Numbers as elements

::: Factors and multiples
? ξ = whole numbers from 1 to 20, A = multiples of 3, B = factors of 36. List A ∩ B′.
A: 3, 6, 9, 12, 15, 18
B: 1, 2, 3, 4, 6, 9, 12, 18
= &#123;15&#125;
:::

"Whole numbers from 1 to 20" rules out the 36 itself. Always read the line with ξ twice.

If A ∩ B = ∅, the two sets are **disjoint**. Then draw the circles apart. If A ⊆ B, draw one inside the other.

## Common mistakes

1. n(A) read as "only A". It includes the middle.
2. An element listed twice in a union
3. &#123;∅&#125; written for the empty set

## Check yourself

1. A = &#123;p, q, r&#125;. How many subsets has A?
2. n(A) = 14, n(B) = 9, n(A ∪ B) = 18. Find n(A ∩ B).
3. Describe A ∩ B if A = &#123;rectangles&#125; and B = &#123;rhombuses&#125;.
4. A ⊆ B. Simplify A ∪ B and A ∩ B′.

*(1: 8, with ∅ and A itself. 2: 5. 3: the squares. 4: B and ∅)*
