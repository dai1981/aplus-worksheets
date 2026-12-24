## Two brackets, four rooms

How do you calculate 13 × 24? 10 × 20, 10 × 4, 3 × 20 and 3 × 4: 200 + 40 + 60 + 12 = 312. Four little multiplications. With two brackets it's exactly the same.

!mul x 4 / x 3 / x^2 4x 3x 12 | (x + 3)(x + 4) = x² + 7x + 12

The two rooms in the diagonal, 4x and 3x, belong together, and they make up the middle. Forget them and you've lost half of the house.

::: With a minus
? Expand (x − 5)(x + 2).
x^2 + 2x − 5x − 10
= x^2 − 3x − 10
:::

::: With a number in front
? Expand (2x + 3)(x − 4).
2x^2 − 8x + 3x − 12
= 2x^2 − 5x − 12
:::

## Three that you should know

!mul x 5 / x 5 / x^2 5x 5x 25 | (x + 5)² has two equal rooms: x² + 10x + 25.

| Pattern | Expanded |
| (a + b)^2 | a^2 + 2ab + b^2 |
| (a − b)^2 | a^2 − 2ab + b^2 |
| (a + b)(a − b) | a^2 − b^2 |

(x + 5)^2 = x^2 + 25 is the most famous mistake in school algebra. Put in x = 1: 6^2 = 36, but 1 + 25 = 26. The 10 that's missing is the 10x.

You can use the patterns for mental arithmetic too. 52^2 = 2500 + 200 + 4 = 2704. And 48 × 52 is (50 − 2)(50 + 2), so 2500 − 4 = 2496.

## Backwards: x^2 + bx + c

Look at the four rooms again. The last number is the *product* of the two numbers, and the middle one is their *sum*.

**Find two numbers that multiply to c and add to b.**

::: Make a list
? Factorise x^2 + 11x + 24.
1 × 24 (sum 25), 2 × 12 (14), 3 × 8 (11), 4 × 6 (10)
= (x + 3)(x + 8)
:::

First look at the signs. They tell you a lot before you've calculated anything.

| c | b | The two numbers |
| + | + | both positive |
| + | − | both negative |
| − | + | different, the larger is + |
| − | − | different, the larger is − |

::: c is negative
? Factorise x^2 − 5x − 36.
Different signs, difference 5: 4 and 9
Middle −5, so the 9 gets the minus.
Check: 4 × (−9) = −36 and 4 − 9 = −5
= (x + 4)(x − 9)
:::

When c is negative, you're looking for a pair with a certain *difference*. When it's positive, a certain sum.

## In which order?

1. **Is there a common factor?** Take it out first. 3x^2 − 12x − 63 = 3(x^2 − 4x − 21) = 3(x + 3)(x − 7).
2. **Only two terms, both squares, with a minus?** Difference of two squares: 49 − x^2 = (7 + x)(7 − x).
3. **First and last are squares?** Could be a perfect square: x^2 − 12x + 36 = (x − 6)^2. Check the middle: 2 × 6 = 12.
4. **Otherwise** sum and product.

And x^2 + 9? With a plus in between it can't be done. No two real numbers multiply to 9 and add to 0.

And x^2 + 3x + 5? 1 × 5 is the only pair, and its sum is 6. So it can't be done with whole numbers. Not everything factorises, just as not every number can be divided by 7.

## What's it good for? Zero!

If a product is zero, at least one factor has to be zero. That's true only for zero, and it turns one hard equation into two easy ones.

::: Solve
? x^2 + 3x = 28
Everything on one side: x^2 + 3x − 28 = 0
(x + 7)(x − 4) = 0
Check: 49 − 21 = 28 and 16 + 12 = 28
= x = −7 or x = 4
:::

Don't solve x(x + 3) = 28 by saying x = 28 or x + 3 = 28. That works only when there's a 0 on the right.

And please don't divide x^2 = 6x by x. You'd lose the solution x = 0. Better: x^2 − 6x = 0, x(x − 6) = 0, so x = 0 or x = 6.

::: A garden
? A garden is 5 m longer than it's wide and has an area of 84 m^2. How wide is it?
w(w + 5) = 84
w^2 + 5w − 84 = 0
(w + 12)(w − 7) = 0
w = −12 makes no sense.
= 7 m wide (and 12 m long)
:::

## Why does this trick work?

Choose a number. Multiply the number before it by the number after it. Add 1. You always get the square of your number: 7 × 9 + 1 = 64 = 8^2. With letters: (n − 1)(n + 1) + 1 = n^2 − 1 + 1. Now find out what happens with the numbers *two* before and two after.

And one more: squares of numbers that end in 5. 35^2: take 3 × 4 = 12 and put 25 behind it: 1225. For 65^2, 6 × 7 = 42, so 4225. Start with (10n + 5)^2 and show why it always works.

## For parents and carers

There's a simple check for every question on this page. Put x = 10 into the question and into the answer. Expand (x + 3)(x + 4) and you should get 13 × 14 = 182, and x^2 + 7x + 12 is 100 + 70 + 12 = 182. You don't need to know any algebra to help with that.
