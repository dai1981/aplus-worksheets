## A triangle you can write from memory

Ones at the edges. Each number inside is the sum of the two above it.

!draw 480 250 ; t 240 30 "1" 22 #006633 ; t 215 65 "1" 22 #006633 ; t 265 65 "1" 22 #006633 ; t 190 100 "1" 22 #006633 ; t 240 100 "2" 22 #2b2b2b ; t 290 100 "1" 22 #006633 ; t 165 135 "1" 22 #006633 ; t 215 135 "3" 22 #2b2b2b ; t 265 135 "3" 22 #2b2b2b ; t 315 135 "1" 22 #006633 ; t 140 170 "1" 22 #006633 ; t 190 170 "4" 22 #d98a1f ; t 240 170 "6" 22 #d98a1f ; t 290 170 "4" 22 #2b2b2b ; t 340 170 "1" 22 #006633 ; t 115 205 "1" 22 #006633 ; t 165 205 "5" 22 #2b2b2b ; t 215 205 "10" 22 #d98a1f ; t 265 205 "10" 22 #2b2b2b ; t 315 205 "5" 22 #2b2b2b ; t 365 205 "1" 22 #006633 | Orange: 4 + 6 = 10. The top is row *0*, so the last one here is row 5.

It's named after Blaise Pascal, but people in China, Persia and India knew it centuries before him.

## It counts choices

Row 5: 1, 5, 10, 10, 5, 1. These are 5C0, 5C1, 5C2, 5C3, 5C4, 5C5. Why? You choose 2 out of 5 friends, and one of them is Zoe. Either she comes along (then 1 more out of 4: 4C1) or she doesn't (2 out of 4: 4C2). So **5C2 = 4C1 + 4C2 = 4 + 6**. Exactly the rule of the triangle!

## (a + b)ⁿ without sweating

(a + b)⁵ = (a + b)(a + b)(a + b)(a + b)(a + b). To get a³b², two of the five brackets have to give a b. There are 5C2 = 10 ways to choose them. So 10a³b².

::: In full
? (a + b)⁴
= a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴
:::

The powers of a go down, the powers of b go up, together always 4. Check: put in a = b = 1, 16 on both sides.

::: With numbers and a minus
? (2x − 3)³
1(2x)³ + 3(2x)²(−3) + 3(2x)(−3)² + (−3)³
= 8x³ − 36x² + 54x − 27
:::

**Brackets!** (2x)³ is 8x³, not 2x³. And the minus travels along: + − + −.

## Only one term, please

General term: **nCr · a^(n − r) · b^(r)**, and it's term number r + 1.

::: The x⁴
? In (x + 2)⁷, what's in front of x⁴?
x⁴ means r = 3: 7C3 × 2³ = 35 × 8
= 280
:::

::: The one without x
? (x² + {1/x})⁶
Exponent: 2(6 − r) − r = 12 − 3r = 0, so r = 4
= 6C4 = 15
:::

## Heads and tails

10 coins: P(exactly 5 heads) = {10C5//2^(10)} = {252/1024}, about 24.6%. Only a quarter! "Half and half" is the most likely *single* result, but usually it's a bit off.

A row adds up to 2ⁿ. That's also the number of all possible pizzas: 8 toppings, each yes or no, 2⁸ = 256.

## Paths in the city

You're walking 4 blocks east and 3 blocks south, no detours. How many ways? 7 steps, choose which 3 go south: 7C3 = 35. Write at each corner how many ways lead there (from the left plus from above), and Pascal's triangle appears on the street map.

Do this with the real map of your neighbourhood: from home to school, how many shortest ways are there? What if one street is closed? You could take a new one every day. For how long?

## Hidden things

- Second diagonal: 1, 2, 3, 4... Third one: 1, 3, 6, 10, the triangular numbers.
- Rows as numbers: 1, 11, 121, 1331, 14641. Powers of 11!
- Shallow diagonals add up to the Fibonacci numbers.
- Colour all odd numbers down to row 31. You get a famous fractal, the Sierpinski triangle. Hang it on your wall.

## For the course

In MDM4U it's about making the connection: *triangle = combinations = binomial = coins*. Later comes the binomial distribution: nCr p^(r) (1 − p)^(n − r). If you've understood here why nCr stands in front (how many brackets give a b), you already have the next unit half done.
