## Cut a square into four

Take a sheet of paper that is a square. Fold it once down and once across, not in the middle. You get two squares and two rectangles.

!mul a b / a b / a² ab ab b² | A square of side a + b: a², b² and two rectangles ab.

The large square has the side a + b. Its area is the sum of the four parts: **(a + b)^2 = a^2 + 2ab + b^2**. Nobody who has folded this paper ever forgets the 2ab again.

An identity is not an equation to solve. x + 3 = 7 is true for one number. (a + b)^2 = a^2 + 2ab + b^2 is true for all of them. Before you trust an identity, try it with small numbers: for a = 2 and b = 3 both sides give 25.

## The family

| Expand from here | to here | Use it when |
| (a + b)^2 | a^2 + 2ab + b^2 | you square a sum |
| (a − b)^2 | a^2 − 2ab + b^2 | you square a difference |
| (a + b)(a − b) | a^2 − b^2 | the brackets differ in one sign |
| (x + a)(x + b) | x^2 + (a + b)x + ab | x is in both brackets |

Read from left to right you **expand**. Read from right to left you **factorise**. Most of Class 9 algebra is deciding which direction helps.

## Why a² − b² has a product

Cut a small square b × b out of the corner of a square a × a. What is left is an L-shape with the area a^2 − b^2. Cut the L once and turn one piece: it becomes a rectangle, a + b long and a − b wide. Try it with paper, a = 10 cm and b = 4 cm: 100 − 16 = 84, and 14 × 6 = 84.

## Faster than a calculator

::: Near a round number
? 103 × 97
(100 + 3)(100 − 3) = 10000 − 9
= 9,991
:::

::: Square it in your head
? 98^2
(100 − 2)^2 = 10000 − 400 + 4
= 9,604
:::

::: Two squares far apart
? 65^2 − 35^2
(65 + 35)(65 − 35)
100 × 30
= 3,000
:::

## Given the sum and the product

This type comes in nearly every test. a + b = 8 and ab = 11. Find a^2 + b^2. Do not hunt for a and b, they are ugly numbers. Bend the identity:

a^2 + b^2 = (a + b)^2 − 2ab = 64 − 22 = 42.

And (a − b)^2 = (a + b)^2 − 4ab = 64 − 44 = 20. Can you see where the 4 comes from? From +2ab you must go down to −2ab.

## Cubes

(a + b)^3 is (a + b)^2 times one more (a + b). Multiply it out once and you get

a^3 + 3a^2b + 3ab^2 + b^3, or a^3 + b^3 + 3ab(a + b).

Think of a cube cut by three slices: 1 large cube, 1 small cube, 3 flat plates and 3 long sticks. Together that is 8 blocks.

## Factorise in the right order

1. Take out what all terms share: 3x^2 − 12 = 3(x^2 − 4).
2. Count the terms. Two terms: is it a difference of squares? Three terms: find two numbers with the right product and sum.
3. Look again. 3(x^2 − 4) = 3(x + 2)(x − 2).

::: Simplify a fraction
? {x^2 + 7x + 12//x + 3}
Product 12, sum 7: 3 and 4
{(x + 3)(x + 4)//x + 3}
= x + 4, for x ≠ −3
:::

You may cancel **factors**, never terms. In {x + 6//6} the 6 cannot be struck out: put x = 6 and you get 2, not 6.

## Check your work

Put x = 1 into the question and into your answer. For (4m + 8)(4m − 8) with m = 1 you get 12 × (−4) = −48, and 16 − 64 = −48. This check costs ten seconds. It catches a lost 2ab, a wrong sign and a forgotten square on the 4.

## A family game

One player says a two-digit number near 50 or 100. The other squares it aloud with an identity: 47^2 = 2500 − 300 + 9 = 2209. Change roles. Grandparents who learned mental arithmetic at school often win.
