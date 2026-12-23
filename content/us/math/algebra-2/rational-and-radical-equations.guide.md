## Why solutions can be false

Usually, if you do everything right, your solution is right. In this chapter that is not true! You can calculate perfectly and still get a number that does not work. Why?

Take the true sentence x = 3 and square it: x^2 = 9. The new equation has **two** solutions, 3 and −3. Squaring has invented the −3. Something similar happens if you multiply by an expression that may be zero.

So the check is not a polite extra at the end. It is a part of the solution.

## Equations with fractions

Multiply **every** term by the common denominator. After that, there are no fractions any more.

::: Clear the fractions
? Solve {3/x} + {1/2} = {5/x} + {1/4}.
Common denominator: 4x.
12 + 2x = 20 + x.
= x = 8
:::

Check: {3/8} + {4/8} = {7/8}, and {5/8} + {2/8} = {7/8}.

If there is only one fraction on each side, you may cross-multiply. This is the same step, just shorter.

::: A false solution
? Solve {x//x − 5} = 2 + {5//x − 5}.
x must not be 5. Write that down **first**.
Times (x − 5): x = 2(x − 5) + 5.
x = 2x − 5, so x = 5.
= no solution
:::

It feels wrong to end with "no solution" after a clean calculation. But 5 would mean dividing by zero. If you write the forbidden numbers at the top of the page before you begin, you will not overlook it.

::: Two solutions, one of them false
? Solve {x^2//x + 3} = {9//x + 3}.
Forbidden: −3.
x^2 = 9, so x = 3 or x = −3.
= only 3
:::

## Equations with roots

1. Get the root alone on one side.
2. Square **both sides as a whole**.
3. Solve.
4. Check in the original equation.

::: Step 1 is not optional
? Solve √(2x + 3) + 4 = 9.
√(2x + 3) = 5.
2x + 3 = 25.
= x = 11
:::

If you squared at once, you would get a long middle term, and the root would still be there.

::: The right side is a sum
? Solve √(3x + 7) = x − 1.
3x + 7 = (x − 1)^2 = x^2 − 2x + 1.
0 = x^2 − 5x − 6 = (x − 6)(x + 1).
Check 6: √25 = 5, and 6 − 1 = 5. Good.
Check −1: √4 = 2, but −1 − 1 = −2. False.
= x = 6
:::

The picture explains what happened.

!fn -4 9 -4 7 1 1 sqrt(3*x+7) x-1 6,5 | The curve and the line meet only once, at x = 6.

The false solution −1 belongs to the lower half of the curve, −√(3x + 7), which is not drawn. Squaring cannot see the difference between the two halves.

Sometimes you can stop early. √(x + 5) = −3 has no solution at all, since a square root is never negative. You see it before you calculate.

## Two roots

::: Square twice
? Solve √(x + 9) = √x + 1.
Square: x + 9 = x + 2√x + 1.
8 = 2√x, so √x = 4. <!--wrong-->
= x = 16, and the check is 5 = 4 + 1
:::

After the first squaring, one root is left. Isolate it and square again.

## Cube roots and strange exponents

With cube roots you raise both sides to the third power. There, nothing false appears, because every number has exactly one cube root.

x^(2/3) = 16 means: cube root, then squared. Undo both. The square of the cube root is 16, so the cube root is 4 or −4, and x is 64 or −64. Do not lose the negative one!

## Working together

Two people paint a fence. Alone, Ana needs 6 hours and Ben needs 3. Together they need 4.5, right? No, that cannot be: Ben alone is faster than that.

Do not add hours. Add what they get done **in one hour**: {1/6} + {1/3} = {1/2} of the fence. So together they need 2 hours.

::: One of them is unknown
? Together, two pumps empty a pool in 4 hours. Alone, the first one needs 6 hours. How long does the second one need?
{1/6} + {1/x} = {1/4}.
Times 12x: 2x + 12 = 3x.
= 12 hours
:::

Is it plausible? The second pump needs longer alone than both together. Yes. And because it is only half as fast as the first one, it does half as much in the same time.

## A short list for the test

- Forbidden numbers written down before starting?
- Every term multiplied, also the one without a fraction?
- (x − 1)^2 written with its middle term?
- Every solution put into the **original** equation, not into a later line?

The last point is important. In the later lines, the false solution looks perfectly fine. Only the first line knows the truth.
