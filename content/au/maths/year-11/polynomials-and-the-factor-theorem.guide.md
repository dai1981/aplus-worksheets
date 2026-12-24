## Like dividing numbers

47 divided by 5 is 9, remainder 2. You could also write 47 = 5 × 9 + 2. Polynomials work in exactly the same way:

**P(x) = (x − a) × Q(x) + R**

Q is the quotient, and R is the remainder, a plain number. That one line contains the entire topic. Let's see what comes out of it.

## Two theorems out of one line

Put x = a into it. The bracket becomes zero, and everything that's multiplied by it disappears:

P(a) = 0 × Q(a) + R = **R**

That's the **remainder theorem**: the remainder on dividing by (x − a) is P(a). You don't have to divide at all!

And if P(a) = 0? Then the remainder is zero, so P(x) = (x − a) × Q(x), which means that (x − a) is a factor. The other way round too: if (x − a) is a factor, then P(a) = 0. That's the **factor theorem**.

::: Only substitute
? Find the remainder when P(x) = 2x^3 − 5x + 7 is divided by a) x − 1, b) x + 2.
P(1) = 2 − 5 + 7
P(−2) = −16 + 10 + 7
= a) 4, b) 1
:::

For (x + 2) you use **−2**. Ask yourself, "What makes the bracket zero?" For (2x − 3) that's {3/2}.

## Which numbers should I try?

To factorise a cubic, you first need *one* zero. You could try numbers for ever. But if all the coefficients are whole numbers and the first one's 1, then every whole-number zero is a **factor of the last number**.

Why? If a^3 + pa^2 + qa + r = 0, then r = −a(a^2 + pa + q). So a goes into r.

::: Hunt, divide, finish
? Factorise x^3 − 4x^2 − 11x + 30.
Try the factors of 30: ±1, ±2, ±3, ±5, …
P(1) = 16, P(−1) = 36, P(2) = 8 − 16 − 22 + 30 = 0
So (x − 2) is a factor.
(x − 2)(x^2 − 2x − 15)
= (x − 2)(x − 5)(x + 3)
:::

## Dividing without long division

You know that x^3 − 4x^2 − 11x + 30 = (x − 2)(x^2 + **?**x − 15). The first term must be x^2 and the last one −15 (because −2 × −15 = 30). Only the middle's missing. Look at the x^2-terms: ?x^2 − 2x^2 = −4x^2, so ? = −2. Check it with the x-terms: −15x + 4x = −11x. Right!

Or put it into a multiplication grid:

!mul x -2 / x^2 -2x -15 / x^3 -2x^2 -2x^2 4x -15x 30 | Fill in the grid from the top left. The diagonals give −4x² and −11x.

That's quicker than long division, and it has a check built in. But do learn long division as well. You'll need it when there's a remainder.

::: Long division in words
? (x^3 + 2x^2 + 5) ÷ (x + 3)
There's no x-term, so write 0x.
x^2: take away x^3 + 3x^2, left −x^2 + 0x
−x: take away −x^2 − 3x, left 3x + 5
+3: take away 3x + 9, left −4
= x^2 − x + 3, remainder −4
:::

And the check with the theorem: P(−3) = −27 + 18 + 5 = −4. 

## Drawing cubics

From the factors you've got nearly the whole graph.

!fn -4 6 -40 45 1 10 x^3-4*x^2-11*x+30 o,-3,0 o,2,0 o,5,0 | y = (x + 3)(x − 2)(x − 5)

- Each factor gives a zero, and x = 0 gives the y-intercept (30).
- A positive x^3 comes from the bottom left and goes to the top right.
- A factor that appears **twice**, such as (x − 2)^2, *touches* the axis there.
- A factor that appears **three times** goes through it flat, like x^3 at zero.

::: Read off the rule
? A cubic touches the x-axis at −1, cuts it at 4 and goes through (0, −8). Find its rule.
y = a(x + 1)^2(x − 4)
−8 = a × 1 × (−4), so a = 2
= y = 2(x + 1)^2(x − 4)
:::

## Unknown letters

::: Two facts, two letters
? x^3 + ax^2 + bx − 6 has the factor (x − 1), and dividing it by (x + 1) leaves a remainder of −8. Find a and b.
P(1) = 0: 1 + a + b − 6 = 0, so a + b = 5
P(−1) = −8: −1 + a − b − 6 = −8, so a − b = −1
= a = 2, b = 3
:::

## Special cubes

a^3 − b^3 = (a − b)(a^2 + ab + b^2) and a^3 + b^3 = (a + b)(a^2 − ab + b^2). Multiply them out once by yourself and watch the middle terms vanish. The quadratic part never factorises any further.

## The box

!draw 420 230 ; r 85 25 250 170 #dbeee2+G ; r 85 25 42 42 #ffffff+R ; r 293 25 42 42 #ffffff+R ; r 85 153 42 42 #ffffff+R ; r 293 153 42 42 #ffffff+R ; t 106 52 "x" 17 R ; t 314 52 "x" 17 R ; t 210 217 "30 cm" 16 K ; t 52 115 "20 cm" 16 K | Cut out four squares and fold up the sides.

A sheet of card is 30 cm by 20 cm. Cut a square of side x out of each corner and fold it into an open box. Its volume is V = x(30 − 2x)(20 − 2x). For which x is it exactly 1000 cm^3?

Expanding and dividing by 4 gives x^3 − 25x^2 + 150x − 250 = 0. Trying factors of 250 gives x = 5. Then (x − 5)(x^2 − 20x + 50) = 0, and the second bracket has the solutions 10 ± √50. So there's another box, with x = 2.93 cm! (The third solution, 17.07, doesn't work: you can't cut that much out of 20 cm.) Make both of them. They look completely different and hold the same amount.

## For parents and carers

Is there a formula for cubics like the one for quadratics? Yes, and there's a wild story behind it, with secret notes, a public duel of equations and a broken promise in Italy in the 1500s. The names to look up are Tartaglia and Cardano. A good topic for the car.
