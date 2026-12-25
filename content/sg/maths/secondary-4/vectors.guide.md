## Turn left in 300 metres

"Walk 300 m" does not tell you where you end up. "Walk 300 m to the east" does. A quantity with a size **and** a direction is a **vector**: displacement, velocity, force. A quantity with only a size, such as mass or temperature, is a scalar.

In a coordinate grid we write a vector as a column: [[4; −3]] means 4 to the right and 3 down. It is a **movement**, not a place. All arrows with this movement are the same vector, wherever they begin.

!draw 340 190 ; > 40,60 120,120 ; > 200,40 280,100 ; > 140,100 220,160 ; t 80 74 "a" 17 R ; t 246 54 "a" 17 R ; t 180 118 "a" 17 R | Three arrows, but one vector: equal length, equal direction

## Write it properly

A book prints **a** in bold. By hand you underline it. From A to B is AB with an arrow above. And BA is the way back: −AB. It has the same length but the opposite direction.

Do not write a fraction line in a column vector. [[4; −3]] has nothing to do with “4 divided by −3”.

## Magnitude

The length of [[x; y]] is √(x^2 + y^2), Pythagoras once more. We write |a|.

::: Length
? Find the magnitude of [[−5; 12]].
√(25 + 144)
= 13 units
:::

A magnitude is never negative. −5 to the left is still 5 steps.

## Add, subtract, multiply

::: Calculate
? a = [[3; −1]] and b = [[−2; 4]]. Find 2a − 3b.
[[6; −2]] − [[−6; 12]]
= [[12; −14]]
:::

Addition means: first walk a, then b. Put the arrows **tip to tail**. The order makes no difference: you walk along the other two sides of the parallelogram and arrive at the same corner.

Subtraction a − b means a + (−b): turn b round and add.

The multiple ka: |k| times as long, with k < 0 in the opposite direction.

## Parallel vectors

b is parallel to a if b = ka for some number k. Compare the ratios.

::: Parallel?
? Are [[6; −9]] and [[−4; 6]] parallel?
−4 ÷ 6 = −{2/3} and 6 ÷ (−9) = −{2/3}
= Yes, k = −{2/3}. They point in opposite directions.
:::

::: Unknown component
? [[p; 10]] is parallel to [[3; −4]]. Find p.
k = 10 ÷ (−4) = −2.5
= p = −7.5
:::

## Position vectors

The position vector of a point P is OP, the way from the origin to P. For P(5, 2) it is [[5; 2]]. Then you get every other vector:

**AB = OB − OA**, end minus beginning.

Why? To go from A to B you may go over O: AO + OB = −OA + OB.

::: Between two points
? A(1, 7), B(9, 1). Find AB and its length.
[[9; 1]] − [[1; 7]] = [[8; −6]]
√(64 + 36)
= 10 units
:::

::: Find the point
? AB = [[−3; 5]] and B is (4, −2). Find A.
OA = OB − AB = [[4 + 3; −2 − 5]]
= A(7, −7)
:::

::: Parallelogram
? P(2, 1), Q(6, 3), R(5, 8). PQRS is a parallelogram. Find S.
SR = PQ = [[4; 2]], so OS = [[5 − 4; 8 − 2]]
= S(1, 6)
:::

In PQRS, PQ and **SR** are the equal vectors, not PQ and RS. The letters run round the figure.

## A river

::: Boat and current
? A bumboat steers straight across a river at 4 m/s, the current is 1.5 m/s. How fast does it really move, and how far off its course does it drift? The river is 80 m wide.
Velocity [[1.5; 4]], magnitude √(2.25 + 16) = 4.27 m/s
80 ÷ 4 = 20 s, 20 × 1.5
= 4.27 m/s (3 s.f.), 30 m downstream
:::

The time for the crossing depends only on the 4 m/s. The current carries you sideways, but it does not hold you up.

## Common mistakes

1. OA − OB for AB
2. |a + b| = |a| + |b|. Only if both have the same direction!
3. Point (5, 2) and vector [[5; 2]] mixed up in the final answer

## Check yourself

1. a = [[−1; 6]], b = [[3; 2]]. Find a + 2b and its magnitude.
2. C(−2, 3), D(4, 11). Find |CD|.
3. For which k is |[[k; 8]]| = 10?
4. A(1, 2), B(3, 5), C(7, 11). Are they collinear?

*(1: [[5; 10]], 11.2. 2: 10. 3: 6 or −6. 4: AB = [[2; 3]] and BC = [[4; 6]] = 2AB with B in common, so yes)*
