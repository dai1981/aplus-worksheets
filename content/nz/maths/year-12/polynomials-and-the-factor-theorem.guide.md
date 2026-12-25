## The suitcase rule

An airline allows length + width + height = 158 cm. Someone wants a square front (x by x) and as much volume as possible. V = x × x × (158 − 2x) = 158x² − 2x³. A **cubic**.

Zeros: x = 0 and x = 79. Between them there's a hill. Somewhere on the slope the volume is 100 000 cm³. Where exactly? 2x³ − 158x² + 100 000 = 0. There's no simple formula for that. In this unit you'll learn how to crack equations like it when they have a nice solution, and to understand the picture when they don't.

## Zero, factor, crossing: three words for one thing

For p(x) = x³ − 2x² − 5x + 6:

- p(3) = 27 − 18 − 15 + 6 = **0**
- so **(x − 3)** is a factor
- so the graph crosses the x-axis at **3**

If you know one, you know all three. That's the factor theorem.

## Which number do I try?

Only divisors of the last number. For + 6: ±1, ±2, ±3, ±6. Why? Multiply (x − a)(x − b)(x − c): the last number is −abc. So whole-number zeros have to divide it.

Start with 1: add up all the coefficients. 1 − 2 − 5 + 6 = 0 → (x − 1) is a factor. Done in three seconds.

## Dividing with a grid

::: (x³ − 2x² − 5x + 6) ÷ (x − 1)
? (x − 1)(x² + bx − 6): the first and the last are clear, x × x² and −1 × −6.
Look at x²: b − 1 = −2, so b = −1
Check on x: −6 − b = −6 + 1 = −5 ✓
x² − x − 6 = (x − 3)(x + 2)
= (x − 1)(x − 3)(x + 2)
:::

It's quicker than long division, and you check it as you go along.

## With a remainder

2x³ + x − 5 divided by (x − 2): the remainder is simply p(2) = 16 + 2 − 5 = **13**. No division necessary. For (x + 2) it's p(−2). For (2x − 1) it's p({1/2}).

::: Two unknowns
? p(x) = x³ + ax² + bx − 12 has the factors (x − 2) and (x + 3).
p(2) = 0: 8 + 4a + 2b − 12 = 0 → 2a + b = 2
p(−3) = 0: −27 + 9a − 3b − 12 = 0 → 3a − b = 13
Add: 5a = 15
= a = 3, b = −4. And the third factor is (x + 2)
:::

## Draw it without a calculator

y = (x − 1)(x − 3)(x + 2)

!fn -3 4 -10 10 1 2 (x-1)*(x-3)*(x+2) A,-2,0 B,0,6 C,1,0 D,3,0 | Three zeros and (0, 6) are enough for a sketch

1. Zeros: −2, 1, 3
2. y-intercept: −1 × −3 × 2 = 6
3. For very large x: x³ is positive, so it goes up on the right
4. What happens at a **double** zero? (x − 1)²(x + 2): at 1 it *touches* the axis and turns back. With (x − 1)³ it goes through flat, like a snake.

## From the graph to the equation

Touches at x = −1, crosses at x = 4, goes through (0, −8): y = a(x + 1)²(x − 4). −8 = a × 1 × (−4) → a = 2. **y = 2(x + 1)²(x − 4)**. The specifications for the Level 2 algebra and calculus exams talk about forming polynomials from contexts. This is what they mean.

## Not every quadratic goes on

x³ − 8 = (x − 2)(x² + 2x + 4). Discriminant 4 − 16 < 0. No more real zeros. A cubic has **at least one** (it comes from below and goes up, so it has to cross over somewhere) and at most three.

## Try these

1. Is (x + 1) a factor of x³ + 4x² + x − 2?
2. Factorise x³ − 6x² + 11x − 6.
3. The remainder for x⁴ − 3x + 1 divided by (x + 2)?
4. x³ + kx − 10 has the factor (x − 2). k?

*Answers: p(−1) = 0, yes. (x − 1)(x − 2)(x − 3). 23. k = 1.*

## For families

If your student's stuck on a cubic, ask: "What do you get for x = 1? For −1? For 2?" Guessing isn't cheating here. It's the method. It's only important that they can say *why* you're only allowed to try the divisors of the last number.
