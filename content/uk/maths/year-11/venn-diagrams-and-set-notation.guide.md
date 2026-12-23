## A new alphabet

| Sign | Read it as |
| ξ | everything that we’re talking about |
| ∈ | "is in" |
| ∉ | "isn’t in" |
| A ∩ B | in A **and** in B |
| A ∪ B | in A **or** in B (or in both) |
| A′ | **not** in A |
| ∅ | empty: nobody at home |

∩ looks like an *n*: "a**n**d" with an n in it. ∪ looks like a *U*: **u**nion, everything united.

"Or" in maths is generous. "Do you play football or tennis?" If you play both, the answer is yes.

## Three curly lines

&#123;x : x is a prime number, x < 12&#125; is read: "all x **such that** x is a prime and less than 12". So &#123;2, 3, 5, 7, 11&#125;. The colon means "such that".

## Fill it from the inside

::: 60 pupils
? 34 have a brother, 29 have a sister, and 11 have neither. How many have both?
With at least one: 60 − 11 = 49
34 + 29 = 63. That’s 14 too many. Those were counted twice.
= 14
:::

!draw 430 190 ; r 15 12 260 165 W+K ; c G 3 "M105 35a58 58 0 1 0 0.1 0Z" ; c O 3 "M180 35a58 58 0 1 0 0.1 0Z" ; t 78 98 "20" 18 G ; t 142 98 "14" 18 ; t 208 98 "15" 18 O ; t 252 166 "11" 17 ; t 60 32 "B" 17 G ; t 226 32 "S" 17 O ; t 32 32 "ξ" 17 ; t 350 70 "34 − 14 = 20" 15 G ; t 350 94 "29 − 14 = 15" 15 O ; t 350 126 "together 60" 15 | Middle first. Then "only" brother, "only" sister, and outside.

"34 have a brother" does **not** mean 34 in the left part. It means the whole left circle. The word **only** makes the difference.

## Shade it: with two pens

What is A ∩ B′? Hatch A one way, and B′ (everything outside B) the other way. Where there are *both* hatchings, there’s ∩. Where there’s *any* hatching, there’s ∪.

| Set | In words |
| A ∩ B′ | only A |
| (A ∪ B)′ | outside, neither of them |
| A′ ∪ B | everything except "only A" |
| (A ∩ B)′ | everything but the middle |

::: Two that look alike
? Is (A ∪ B)′ the same as A′ ∩ B′? And as A′ ∪ B′?
Not (tea or coffee) = no tea **and** no coffee.
= The first: yes. The second: no.
:::

"I don’t like tea or coffee" means: neither. When you take "not" inside the brackets, *or* becomes *and*. That is one of De Morgan’s laws, named after a professor in London. Every programmer trips over it at least once.

## Probabilities

::: Use the picture
? From our 60 pupils one is chosen. What is P(B ∪ S)? And P(B′)?
{49/60}. And 60 − 34 = 26 have no brother.
= {49/60} and {26/60} = {13/30}
:::

::: "Given that"
? A pupil has a sister. What’s the probability that she has a brother as well?
Only the 29 with a sister count now. 14 of them.
= {14/29}
:::

Put your hand over everything outside the circle S. What you still see is your new world.

**P(A ∪ B) = P(A) + P(B) − P(A ∩ B)**: add, and take away once what you’ve counted twice.

## Independent?

Two events are independent if P(A ∩ B) = P(A) × P(B).

::: Test
? P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8. Are A and B independent?
P(A ∩ B) = 0.6 + 0.5 − 0.8 = 0.3
0.6 × 0.5 = 0.3
= Yes
:::

## Three circles

Eight areas. Again from the inside out: first "all three", then the pairs (take away the three!), then the singles, then outside.

::: At the chip shop
? 50 customers. Salt 31, vinegar 25, ketchup 20. Salt and vinegar 15, salt and ketchup 10, vinegar and ketchup 8, all three 5. How many want nothing?
Only two of them: 10, 5, 3.
Only salt: 31 − 10 − 5 − 5 = 11. Only vinegar: 25 − 10 − 3 − 5 = 7. Only ketchup: 20 − 5 − 3 − 5 = 7.
Together: 5 + 18 + 25 = 48
= 2
:::

If a number turns out negative, you’ve forgotten to take away the middle.

## With x

::: An unknown middle
? n(A) = 3x, n(B) = 2x + 4, n(A ∩ B) = x, outside 6. There are 38 altogether. Find x.
3x + (2x + 4) − x + 6 = 38
4x = 28
= 7
:::

## Subsets

B ⊂ A: all of B lies inside A. All squares are rectangles, so *squares ⊂ rectangles*. But 3 ∈ &#123;1, 2, 3&#125; for a single thing. A box in a cupboard, or an apple in a box.

How many subsets has &#123;a, b, c&#125;? For each letter there are two choices, in or out: 2 × 2 × 2 = 8. The empty one counts, too. With 10 toppings a pizzeria can make 1,024 different pizzas.

## Mr Venn’s window

John Venn was a lecturer in Cambridge, and he published his circles in 1880. He also built a machine that could bowl cricket balls. It is said to have bowled out one of the best Australian batsmen four times in a row. In the dining hall of his college there’s a stained-glass window with three coloured circles that overlap. It must be the only church-like window in the world with a maths diagram in it. (Nearly: in the same hall there are a few more.)

## Search engines think in sets

"cats AND dogs" is ∩. "cats OR dogs" is ∪. "jaguar NOT car" is A ∩ B′. If you get too many results, use AND. If you get too few, use OR.
