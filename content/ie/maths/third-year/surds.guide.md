## The length that would not fit

Draw a square with sides of 1 cm. How long is its diagonal? Pythagoras gives a number whose square is 2. The calculator says 1.414213562. Square that and you do not get exactly 2. However many decimals you take, you never do.

So we write **√2** and leave it alone. It is not an unfinished sum. It is the exact answer.

## Why no fraction will do

Suppose {a/b} were exactly √2, in its lowest terms.

- Square both sides: a^2 = 2b^2. So a^2 is even, and therefore a is even. (Odd times odd is always odd.)
- Write a as 2k. Then 4k^2 = 2b^2, so b^2 = 2k^2. Now b is even as well.
- But if both are even, the fraction was not in its lowest terms.

We started with something reasonable and ran into a contradiction, so the starting point was wrong: √2 is **irrational**. The Greeks knew this over two thousand years ago, and it is one of the most famous proofs there is.

You can still *draw* it exactly. Put a right-angled triangle on that diagonal with a new side of 1, and its longest side is √3. Another gives √4, then √5. Keep going and you get a snail shell of square roots.

!draw 330 250 ; p H+G 150,150 210,150 210,90 ; p L+G 150,150 210,90 167.6,47.6 ; p H+G 150,150 167.6,47.6 105.2,42.5 ; p L+G 150,150 105.2,42.5 53.7,82.2 ; t 180 166 "1" 13 ; t 222 124 "1" 13 ; t 198 128 "√2" 13 O ; t 197 60 "1" 13 ; t 171 92 "√3" 13 O ; t 136 36 "1" 13 ; t 118 92 "2" 13 O ; t 70 56 "1" 13 ; t 92 128 "√5" 13 O | Each outer side is 1. The spokes are √2, √3, √4 and √5

## Splitting and joining

√(a × b) = √a × √b. You can see it with squares you know: √(4 × 9) is √36, which is 6, and √4 × √9 is 2 × 3.

For adding there is no such rule. √(9 + 16) is √25, which is 5. But √9 + √16 is 7. **Never split a root over a plus sign.**

::: Make it as simple as possible
? Write √72 in its simplest form.
Look for the largest square number that divides 72: 4, 9, 16, 25, **36**
√36 × √2
= 6√2
:::

If you only spot 9, you get 3√8, and √8 can be split again into 2√2. You still arrive at 6√2, just one step later.

## Treat surds like apples

3√2 + 5√2 = 8√2, as three apples and five apples are eight apples. But √2 + √3 stays as it is: apples and pears.

Often the matching surds are hidden until you simplify.

::: Hidden partners
? Simplify √50 + √18 − √8.
5√2 + 3√2 − 2√2
= 6√2
:::

Multiply the outside with the outside and the inside with the inside: 2√3 × 4√5 is 8√15. And √a × √a is simply a.

## Brackets that get rid of roots

::: Two brackets
? Expand (√5 + 2)(√5 − 2).
√5 × √5 is 5. The middle terms, −2√5 and +2√5, cancel. Last: −4
5 − 4
= 1
:::

It is the difference of two squares in disguise. Compare (√5 + 2)^2: that has the middle terms twice, so it is 9 + 4√5.

## Tidying a root from the bottom

{6//√3} is a correct number but an awkward one. Multiply top and bottom by √3. That is multiplying by 1, so the value does not change.

{6//√3} = {6√3//3} = 2√3

This is called rationalising the denominator, and you will do plenty of it at Leaving Certificate. In the days before calculators it mattered a lot: dividing by 1.732 by hand is a misery, while doubling 1.732 is nothing.

## Exact or rounded?

If a question says “in the form a√b”, or “exact value”, or “in surd form”, a decimal gets few marks or none. If it says “to one decimal place”, work in surds and round once at the end.

| Rational | Irrational |
| 0.75, {1/3}, 0.333…, √49 | √2, √50, π, 1 + √3 |

A root sign alone does not make a number irrational. √49 is just 7 wearing a hat.

## Check yourself

1. Simplify √45 + √20.
2. A rectangle is √12 cm by √3 cm. Find its area and its perimeter.
3. Kevin says √(x^2 + 9) is x + 3. Show with one number that he is wrong.

*Answers: 1. 5√5. 2. Area 6 cm², perimeter 6√3 cm. 3. With x = 4 the root is 5, but x + 3 is 7.*
