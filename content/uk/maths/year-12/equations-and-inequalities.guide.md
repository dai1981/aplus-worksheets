## What does "simultaneous" look like?

Every equation with x and y is a curve. Solving two of them at the same time means: where do they **cross**? If you keep this picture in mind, you’ll always know how many answers to expect.

!fn -4 5 -4 12 1 2 x^2-x-2 x+1 .A,-1,0 .B,3,4 | y = x² − x − 2 and y = x + 1 meet twice.

::: Substitute
? y = x² − x − 2 and y = x + 1
x² − x − 2 = x + 1
x² − 2x − 3 = (x − 3)(x + 1) = 0
Back into the *straight line*.
= (3, 4) and (−1, 0)
:::

::: The line isn’t ready yet
? 2x + y = 7 and x² + xy = 12
y = 7 − 2x
x² + x(7 − 2x) = 12
−x² + 7x − 12 = 0, so (x − 3)(x − 4) = 0
= (3, 1) and (4, −1)
:::

Choose the letter that has no number in front. Otherwise you get fractions, and then you’ve got to square them.

## Touching: the discriminant

If the line is a **tangent**, both crossing points fall together. Then the quadratic has one solution: b² − 4ac = 0.

::: Find k
? For which values of k is y = kx − 4 a tangent to y = x² + 5?
x² − kx + 9 = 0
k² − 36 = 0
= k = 6 or k = −6
:::

- Two points: b² − 4ac > 0.
- One: = 0.
- None: < 0.

This is one of the most popular combinations at A level. Look out for "touches", "does not meet", "meets at two distinct points".

## Quadratic inequalities with k

::: From one into the other
? For which k does kx² + 4x + k = 0 have real roots? (k ≠ 0)
16 − 4k² ≥ 0
k² ≤ 4
= −2 ≤ k ≤ 2, k ≠ 0
:::

The first inequality is about the discriminant, and it turns out to be a quadratic inequality itself.

## Set notation and intervals

At A level you’re expected to write answers properly.

| Inequality | Interval | Set |
| 1 < x ≤ 6 | (1, 6] | &#123;x : x > 1&#125; ∩ &#123;x : x ≤ 6&#125; |
| x < 2 or x > 5 | (−∞, 2) ∪ (5, ∞) | &#123;x : x < 2&#125; ∪ &#123;x : x > 5&#125; |

Round bracket: the number isn’t in. Square bracket: it is. At ∞ it’s always round, because nobody ever gets there.

And: **∩ for "and"**, one piece. **∪ for "or"**, two pieces. If you write x < 2 ∩ x > 5, the set is empty.

## Fractions: careful!

::: Don’t multiply by x
? Solve {6//x} > 2.
x could be negative, and then the sign would turn. So multiply by x², that is never negative.
6x > 2x²
2x² − 6x < 0, so 2x(x − 3) < 0
= 0 < x < 3
:::

"6 > 2x, so x < 3" would let in x = −1. But 6 ÷ (−1) = −6 isn’t more than 2.

## Two conditions at once

::: The overlap
? x² − 7x + 10 < 0 and 2x + 1 ≥ 7
First: (x − 2)(x − 5) < 0: 2 < x < 5
Second: x ≥ 3
= 3 ≤ x < 5
:::

!ineq 0 8 >= 3 < 5 | Both are true only here.

## Regions

y > x² − 4 is the inside of the parabola, y ≤ x + 2 is under the line. Together: a slice between them. Find the corners as before: x² − 4 = x + 2, so x = 3 and x = −2. In Year 12 you’ll soon be able to work out its area as well.

Dashed for < and >, solid for ≤ and ≥. One test point for each.

## Modelling

::: A market stall
? If a T-shirt costs £p, the profit in a day is P = −2p² + 60p − 250 pounds. For which prices is it more than £150?
−2p² + 60p − 400 > 0
Divide by −2, and *turn the sign*: p² − 30p + 200 < 0
(p − 10)(p − 20) < 0
= Between £10 and £20
:::

Both signs have to be right here: the division by −2 turns it round, and then "< 0" means *between*. Two mistakes would cancel each other out, but don’t rely on that.

::: The oldest one
? Two numbers add up to 10. Their product is 40. Which are they?
x(10 − x) = 40, so x² − 10x + 40 = 0
100 − 160 = −60
= There are no such real numbers
:::

In 1545 Gerolamo Cardano calculated on, nevertheless: 5 + √−15 and 5 − √−15. Added: 10. Multiplied: 25 + 15 = 40. It works! He found it "as subtle as it is useless". Today those numbers are called *complex*, and no mobile phone and no MRI scanner would work without them. If you take Further Maths, you’ll meet them in the first weeks.
