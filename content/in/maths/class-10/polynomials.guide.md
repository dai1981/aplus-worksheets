## A ball leaves the terrace

A child stands on a terrace 3 m above the street and throws a ball upward and forward. Its height above the street is h = −x² + 2x + 3, where x is the distance from the terrace in metres. Where does it land? Exactly where h = 0.

!fn -2 4 -5 5 1 1 -x^2+2*x+3 A,-1,0 B,3,0

The curve meets the x-axis at −1 and at 3. These are the **zeroes** of the polynomial. The value −1 has no meaning for the ball, since it never flew behind the terrace, but it is still a zero of the polynomial. Mathematics gives you all the candidates, and the story picks one.

## Reading zeroes from a picture

Count how often the graph **meets the x-axis**. Nothing else counts.

- Turning points do not count.
- The place where it crosses the y-axis does not count. That is the value for x = 0.
- If the graph only touches the axis, it is one zero, not two.

| Degree | Graph | Zeroes at most |
| 1 | straight line | 1 |
| 2 | parabola | 2 |
| 3 | a curve with up to two bends | 3 |

At most. x² + 4 has a graph that floats above the axis, and no real zero at all.

## Find the zeroes, then verify

This is the standard question, and it has two halves. Many lose marks because they forget the second.

::: Zeroes of 3x² + 10x − 8
? Find them and verify the relationship with the coefficients
Split the middle: 3x² + 12x − 2x − 8
3x(x + 4) − 2(x + 4) = (3x − 2)(x + 4)
Zeroes: 2/3 and −4
Sum: 2/3 − 4 = −10/3, and −b/a = −10/3
Product: 2/3 × (−4) = −8/3, and c/a = −8/3
= Verified
:::

How do you find 12 and −2? Multiply the outer numbers: 3 × (−8) = −24. Now look for two numbers with the product −24 and the sum 10.

## Where the relationship comes from

If α and β are the zeroes, the polynomial can be written as a(x − α)(x − β). Multiply it out:

- a(x − α)(x − β) = ax² − a(α + β)x + aαβ

Compare it with ax² + bx + c, place by place. The number in front of x gives b = −a(α + β), and the last one gives c = aαβ. So **α + β = −b/a** and **αβ = c/a**. The minus comes from the two minus signs in the brackets. If you ever doubt the sign, multiply (x − 2)(x − 3) = x² − 5x + 6: the zeroes add up to 5, and the middle says −5.

## Without finding α and β

For x² − 6x + 4 the zeroes are ugly. But you can calculate with them, because you know their sum, 6, and their product, 4.

| Wanted | Rewrite | Here |
| α² + β² | (α + β)² − 2αβ | 36 − 8 = 28 |
| {1/α} + {1/β} | (α + β) ÷ αβ | 6 ÷ 4 = 1.5 |
| (α − β)² | (α + β)² − 4αβ | 36 − 16 = 20 |
| α²β + αβ² | αβ(α + β) | 4 × 6 = 24 |

Everything is turned into sums and products. That is the only idea in this kind of question.

::: Make a new polynomial
? Find a polynomial whose zeroes are 1 more than those of x² − 6x + 4
New sum: (α + 1) + (β + 1) = 6 + 2 = 8
New product: αβ + α + β + 1 = 4 + 6 + 1 = 11
= x² − 8x + 11
:::

## “A” polynomial, not “the” polynomial

If the sum is {1/2} and the product −3, then x² − {1/2}x − 3 does the job. So do 2x² − x − 6 and 10x² − 5x − 30. They all have the same zeroes, because you may multiply by any number except 0. Usually you choose the one without fractions, and you may write **k(x² − Sx + P)** to show that you know the others.

## A quick look at one unknown

If one zero of x² + kx − 12 is 3, put 3 in: 9 + 3k − 12 = 0, so k = 1. Then the product tells you the other zero without a further equation: −12 ÷ 3 = −4. Does the sum fit? 3 − 4 = −1, and −k is −1 too.

Try it backwards: write down two numbers of your choice, hide them in a quadratic polynomial, and give it to a friend. If your friend finds them within a minute, choose fractions next time.
