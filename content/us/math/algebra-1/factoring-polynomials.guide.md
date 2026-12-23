## Multiplying backward

Factoring is a puzzle: somebody multiplied two parentheses, and you see only the result. Which two were they?

!mul x 3 / x 5 / x^2 3x 5x 15 | (x + 3)(x + 5) = x² + 8x + 15. The 15 is 3 times 5, and the 8 is 3 plus 5.

So for x^2 + 8x + 15 you need two numbers. Their **product** is the last number, and their **sum** is the middle number. That is all.

## Search in order, not by luck

Always list the pairs for the product. The list is short, and you cannot miss the right one.

::: A list of pairs
? Factor x^2 + 11x + 24.
Pairs with the product 24: 1 and 24, 2 and 12, 3 and 8, 4 and 6.
Sums: 25, 14, 11, 10.
= (x + 3)(x + 8)
:::

The signs in the problem tell you which signs the two numbers have. Read the last sign first.

| Last sign | Middle sign | The two numbers | Example |
| + | + | both positive | x^2 + 9x + 20 = (x + 4)(x + 5) |
| + | − | both negative | x^2 − 9x + 20 = (x − 4)(x − 5) |
| − | + | different, the larger one is positive | x^2 + x − 20 = (x + 5)(x − 4) |
| − | − | different, the larger one is negative | x^2 − x − 20 = (x − 5)(x + 4) |

With a minus at the end, look for two numbers with the right **difference**. For x^2 + 5x − 24, which pair of 24 is 5 apart? 8 and 3. The larger one gets the plus: (x + 8)(x − 3).

If no pair fits, the polynomial is prime. x^2 + 5x + 3 has only the pair 1 and 3, with the sum 4. You are finished, and "prime" is the answer.

## A number in front of x²

Here the split method always works. It turns one hard puzzle into the easy one from above.

::: Split the middle
? Factor 6x^2 + 11x − 10.
Multiply first and last: 6 × (−10) = −60.
Find two numbers with the product −60 and the sum 11: 15 and −4.
Split: 6x^2 + 15x − 4x − 10.
Group: 3x(2x + 5) − 2(2x + 5).
= (3x − 2)(2x + 5)
:::

The two parentheses in the grouping line **must** be the same. If they are not, there is a sign mistake. The usual place is the second group: from −4x − 10 you take out −2, and then +5 stays inside, not −5.

It does not matter which of the two numbers you write first. Try −4x + 15x once, and you will reach the same answer.

## First of all, look for a common factor

This step comes before everything else, and it is the one that people skip.

::: Smaller numbers at once
? Factor 4x^2 − 20x − 56.
Every number is divisible by 4: 4(x^2 − 5x − 14).
Product −14, sum −5: −7 and 2.
= 4(x − 7)(x + 2)
:::

Without the first step you would search for two numbers with the product −224. And even if you found (4x − 28)(x + 2), it would not count as "completely factored", because 4x − 28 still has a 4 in it.

Take out letters, too: 6x^3 − 9x^2 = 3x^2(2x − 3). Take the **lowest** power that appears. If a whole term is taken out, a 1 stays: 5x^2 + 5x = 5x(x + 1), not 5x(x).

## Two shapes to recognize

**Two terms with a minus between two squares.** x^2 − 81 = (x + 9)(x − 9), and 25x^2 − 4 = (5x + 2)(5x − 2). Check that both really are squares and that there is really a minus. x^2 + 81 cannot be factored.

**Three terms with squares at both ends.** Take the two roots, multiply them, and double. If you get the middle term, it is a perfect square.

::: Is it a perfect square?
? 9x^2 − 30x + 25
Roots of the ends: 3x and 5. Twice their product: 2 × 3x × 5 = 30x. It fits.
= (3x − 5)^2
:::

But 9x^2 − 20x + 25 has the same ends and a different middle. It is not a perfect square, so never look only at the ends.

## A plan for every problem

1. Is there a common factor? Take it out, and keep it in the answer.
2. Two terms: is it a difference of squares?
3. Three terms: is there a number in front of x^2? If not, use product and sum. If yes, split the middle.
4. Look at every parenthesis again. Can it be factored once more? 3x^4 − 48 = 3(x^2 + 4)(x^2 − 4), and the last one goes on: 3(x^2 + 4)(x + 2)(x − 2).
5. Multiply back.

Step 5 takes twenty seconds, and it makes factoring one of the few topics in which you never have to hand in a wrong answer.

## What is it good for?

A sum like x^2 − 5x − 14 tells you little. The product (x − 7)(x + 2) tells you at once where it is zero, at 7 and −2. That opens the door to quadratic equations, to parabolas, and to shortening fractions with letters. Factoring is rarely the goal. It is the key that you use in the next chapters.
