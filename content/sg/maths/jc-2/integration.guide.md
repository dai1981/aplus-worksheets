## Two questions, one answer

Question 1: Which function has the derivative 3x^2? Question 2: How large is the area under y = 3x^2? These two seem to have nothing to do with each other. That they have the **same** answer is called the Fundamental Theorem of Calculus, and it is perhaps the most beautiful surprise in school mathematics.

::: Why the theorem holds (idea of the proof)
? A(x) is the area under the curve y = f(x) from a to x. What is A′(x)?
Go a tiny bit h further. The new strip is almost a rectangle: A(x + h) − A(x) ≈ f(x) × h
Divide by h and let h go to 0
= A′(x) = f(x). So the area function is an antiderivative of f.
:::

If F is any antiderivative, A and F differ only by a constant, and since A(a) = 0, the area from a to b is F(b) − F(a).

## The definite integral as a limit

Cut the area into n thin rectangles, add them, let n go to infinity. The sign ∫ is an old long S for "sum", and dx is the width of a strip. H2 Paper 1 likes to ask for this sum.

!draw 340 200 ; r 60 146 40 24 #cfe8c9 0 ; r 100 122 40 48 #cfe8c9 0 ; r 140 90 40 80 #cfe8c9 0 ; r 180 50 40 120 #cfe8c9 0 ; - 20,170 320,170 K 2 ; - 60,186 60,10 K 2 ; c B 3 "M60,162 Q150,140 236,28" ; t 80 188 "1" 13 ; t 120 188 "2" 13 ; t 160 188 "3" 13 ; t 200 188 "4" 13 ; t 278 40 "y = f(x)" 14 B | The thinner the strips, the better the sum of the rectangles fits.

::: Sum of rectangles
? Why does {1//n}(({1//n})^2 + ({2//n})^2 + … + ({n//n})^2) approach {1/3} for large n?
It is the sum of n rectangles of width {1//n} under y = x^2 between 0 and 1.
In the limit it is the integral of x^2 from 0 to 1.
= {1/3}
:::

## Powers

∫ x^n dx = {x^(n + 1)//n + 1} + c for n not −1. For n = −1 you would divide by 0. The gap is filled by ln |x| (next unit).

::: Rewrite first
? Find ∫ {x^3 − 4//x^2} dx.
x − 4x^(−2)
= {x^2//2} + {4//x} + c
:::

Differentiate your result in your head: x − {4//x^2}. Right. An integral can **always** be checked in this way. Hardly any other topic gives you this comfort.

::: Find the curve
? {dy//dx} = 6x^2 − 2x, and the curve passes through (1, 5).
y = 2x^3 − x^2 + c
5 = 2 − 1 + c
= y = 2x^3 − x^2 + 4
:::

## Definite: rules

- Swap the limits, and the sign changes.
- From a to b plus from b to c is from a to c.
- A constant factor may go in front.
- c cancels, so leave it out.

::: Unknown limit
? For which k > 0 is the integral of 2x + 1 from 0 to k equal to 12?
k^2 + k = 12
(k + 4)(k − 3) = 0
= k = 3
:::

## Area below the axis

There y is negative, and so is the integral. If a curve crosses the x-axis, the parts cancel each other. For an **area** split at the zeros, or use the modulus.

::: Cancelling
? y = x^3 − 4x between x = −2 and x = 2. Find the integral and the area.
Integral: 0, because the curve is odd (symmetrical about the origin).
From −2 to 0: [{x^4//4} − 2x^2] = 0 − (4 − 8) = 4
= integral 0, area 8
:::

On the GC type |x^3 − 4x| and let it integrate from −2 to 2. Good for checking, but "exact value" forbids it as the only solution.

::: Between two curves
? Find the area between y = 6x − x^2 and y = 2x.
Crossing: 4x − x^2 = 0, x = 0 and 4
∫ (upper − lower) = ∫ (4x − x^2) dx = [2x^2 − {x^3//3}] from 0 to 4
32 − {64/3}
= {32/3}
:::

Upper minus lower works also if both curves lie below the axis.

With respect to the **y-axis**: ∫ x dy with limits on the y-axis. Often easier for curves like x = y^2 + 1.

## Turn it round

If the area under y = f(x) rotates about the x-axis, each strip becomes a thin disc: radius y, thickness dx. So V = π∫ y^2 dx.

::: A vase
? y = √x, 0 ≤ x ≤ 9, rotates about the x-axis. Find the volume.
π∫ x dx = π[{x^2//2}] from 0 to 9
= {81π//2}
:::

For the ring between two curves take π∫ (R^2 − r^2) dx, **not** π∫ (R − r)^2 dx.

## Common mistakes

1. c missing
2. ∫ x^2 × x^3 dx integrated factor by factor
3. π forgotten in volumes

## Check yourself

1. ∫ (√x + 1)^2 dx
2. Find the area between y = x^2 − 9 and the x-axis.
3. The integral of f from 1 to 5 is 7, from 3 to 5 it is 10. What is it from 1 to 3?
4. The line y = {1/2}x, 0 ≤ x ≤ 6, rotates about the x-axis. Find the volume, and check with the formula for a cone.

*(1: {x^2//2} + {4/3}x^(3/2) + x + c. 2: 36. 3: −3. 4: 18π)*
