## An endless root

What is √(2 + √(2 + √(2 + …))), if it goes on for ever?

Call it x. Look closely: under the first root there is a 2, and then the whole thing again. So x = √(2 + x). Square both sides: x^2 = 2 + x, and so (x − 2)(x + 1) = 0. The answer cannot be negative. The monster is just 2.

Type it into a calculator step by step: 1.414, 1.848, 1.962, 1.990, … It works.

You have used a surd equation without noticing. This page is about handling them safely.

## Squaring can invent answers

::: Always go back
? Solve √(x + 7) = x + 1.
Square both sides: x + 7 = x^2 + 2x + 1
x^2 + x − 6 = 0, so x = 2 or x = −3
Test 2: √9 = 3 and 2 + 1 = 3. Right.
Test −3: √4 = 2 but −3 + 1 = −2. Wrong.
= x = 2
:::

Where did −3 come from? 2 and −2 are different, but their squares are the same. Squaring wipes out that difference. So in this type of question the test is **part of the solution**, and marks are given for it.

Before you square, get the root alone on one side. If you square √x + 3 as it stands, you get x + 6√x + 9, and the root is still there.

## Two terms on the bottom

To clear √3 from a denominator, multiply by √3. But what about 2 + √3? Multiplying by itself does not help. Use its **conjugate**, with the sign changed: the middle terms cancel and the roots vanish.

::: The conjugate
? Write {4//3 − √5} in the form a + b√5.
Multiply top and bottom by 3 + √5.
Bottom: 9 − 5 = 4
Top: 4(3 + √5)
= 3 + √5
:::

Exactly the same trick works for dividing complex numbers, with 3 + 2i and 3 − 2i. If you learn it well here you get it there for nothing.

## The golden rectangle

Cut a square off a golden rectangle, and what is left is a golden rectangle again, only smaller.

!draw 340 220 ; r 30 20 161.8 160 L+G 0 ; r 191.8 20 100 160 H+G 0 ; t 110 105 "1 by 1" 15 ; t 110 200 "1" 14 ; t 242 200 "φ − 1" 14 O ; t 18 105 "1" 14 | The whole rectangle has long side φ and short side 1

Its long side φ must satisfy {φ/1} = {1//φ − 1}. That gives φ^2 − φ − 1 = 0 and φ = {1 + √5//2}, about 1.618.

Because φ^2 = φ + 1, every power of φ can be written with φ alone. φ^3 is φ^2 + φ, or 2φ + 1. And 1 over φ is φ − 1. A calculator shows it: 1.618…, 2.618… and 0.618… all end in the same figures.

## Powers with fractions

a^(m/n): the bottom is the root, the top is the power, and a minus means one over.

::: All at once
? Simplify {x^(1/2) × x^(5/2)//x^(−1)}.
Top: {1/2} + {5/2} = 3
Dividing by x^(−1): 3 − (−1)
= x^4
:::

::: An equation
? Solve x^(2/3) = 9.
Raise both sides to the power {3/2}: the powers cancel on the left.
9^(3/2) is 3^3 = 27
But squaring is hidden inside, so −27 works as well.
= x = 27 or x = −27
:::

Check −27: its cube root is −3, squared is 9.

## A pendulum on a string

The time for one full swing is T = 2π√(l ÷ g). How long must the string be for a swing of exactly 2 seconds, with g = 9.8?

Undo it from the outside in: T ÷ 2π, then square, then times g. That gives l = g × (T ÷ 2π)^2, about 0.993 m. Nearly a metre, and for a while people really thought of defining the metre in that way.

If you want the swing to take twice as long, you need a string four times as long. The square root is to blame.

## Check yourself

1. Write {6//√7 − 1} with a whole number below the line.
2. Solve √(2x + 3) = x.
3. What is √(6 + √(6 + √(6 + …)))?

*Answers: 1. √7 + 1. 2. x = 3; −1 fails the test. 3. x^2 = 6 + x, so 3.*
