## A rectangle with two names

Algebra discs and tiles make a promise: if you can lay the pieces into a rectangle, you can write the total as a product.

!draw 340 210 ; r 60 40 110 110 #a9d3f0 0 ; r 170 40 90 110 #cfe8c9 0 ; r 60 150 110 44 #cfe8c9 0 ; r 170 150 90 44 #f6d48c 0 ; t 115 100 "x²" 20 ; t 215 100 "5x" 18 ; t 115 178 "2x" 18 ; t 215 178 "10" 18 ; t 115 30 "x" 17 ; t 215 30 "5" 17 ; t 44 100 "x" 17 ; t 44 178 "2" 17 | (x + 5)(x + 2) = x² + 7x + 10

- Reading from the sides: (x + 5)(x + 2). That is the **factorised** form.
- Adding the four pieces: x^2 + 7x + 10. That is the **expanded** form.

Expanding means going from the frame to the pieces, factorising means finding the frame. Many Singapore classrooms use this frame, the **multiplication frame**, for both.

## Expand

::: With a minus and a coefficient
? (2x − 3)(x + 4)
2x × x = 2x^2, 2x × 4 = 8x
−3 × x = −3x, −3 × 4 = −12
= 2x^2 + 5x − 12
:::

Four products, always. If a third term joins, there are six: (x + 2)(x^2 − x + 3) = x^3 + x^2 + x + 6.

## Three identities to know by heart

| Identity | In words |
| (a + b)^2 = a^2 + 2ab + b^2 | square, double product, square |
| (a − b)^2 = a^2 − 2ab + b^2 | only the middle is negative |
| (a + b)(a − b) = a^2 − b^2 | the middle terms cancel |

**Why 2ab?** In the frame for (a + b)^2 there are two equal rectangles a × b. If you write a^2 + b^2, you have thrown both away. With numbers: (3 + 4)^2 = 49, but 9 + 16 is only 25.

::: Fast mental arithmetic
? 998 × 1002, and 51^2
(1000 − 2)(1000 + 2) = 1 000 000 − 4
(50 + 1)^2 = 2500 + 100 + 1
= 999 996 and 2601
:::

::: Use what you know
? a + b = 9 and ab = 14. Find a^2 + b^2.
a^2 + b^2 = (a + b)^2 − 2ab
81 − 28
= 53
:::

## Factorise x² + bx + c

Look for two numbers with the product c and the sum b.

::: Read the signs first
? x^2 − 5x − 24
Product −24: different signs. Sum −5: the bigger one is negative.
−8 and 3
= (x − 8)(x + 3)
:::

| c | b | Signs in the brackets |
| + | + | both + |
| + | − | both − |
| − | any | one of each |

## Factorise ax² + bx + c

::: With the frame
? 6x^2 + 7x − 3
Corners: 6x^2 and −3. The product of the corners is −18x^2.
Two terms with product −18x^2 and sum 7x: 9x and −2x
6x^2 + 9x − 2x − 3 = 3x(2x + 3) − 1(2x + 3)
= (2x + 3)(3x − 1)
:::

This works because in every frame the products along both diagonals are equal. In the picture above: x^2 × 10 = 5x × 2x.

## Grouping

::: Four terms
? 2ax − 6a + bx − 3b
2a(x − 3) + b(x − 3)
= (x − 3)(2a + b)
:::

If the brackets do not agree, try −1 as a factor: 3 − x = −(x − 3).

## The order of thinking

1. Is there a **common factor**? Take it out first: 3x^2 − 12 = 3(x^2 − 4)
2. Two terms: difference of two squares? 3(x + 2)(x − 2)
3. Three terms: a perfect square, or the frame
4. Four terms: group
5. Expand to check

::: Do not stop too early
? 2x^3 − 50x
2x(x^2 − 25)
= 2x(x + 5)(x − 5)
:::

x^2 + 25 has no such factors. A **sum** of two squares cannot be split with real numbers.

## Prove with identities

::: Odd squares
? Show that the difference of the squares of two consecutive odd numbers is a multiple of 8.
(2n + 1)^2 − (2n − 1)^2
= [(2n + 1) + (2n − 1)][(2n + 1) − (2n − 1)]
4n × 2
= 8n
:::

## Check yourself

1. Expand (3x − 2)^2.
2. Factorise x^2 − 2x − 63.
3. Factorise 4x^2 − 12xy + 9y^2.
4. Factorise 3x^2 − 10x + 8.
5. Find 73^2 − 27^2 without a calculator.

*(1: 9x^2 − 12x + 4. 2: (x − 9)(x + 7). 3: (2x − 3y)^2. 4: (3x − 4)(x − 2). 5: 46 × 100 = 4600)*
