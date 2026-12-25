## The bungy jump and x²

Without air resistance you fall about 5t² metres in t seconds. The Nevis bungy near Queenstown has a drop of 134 m. How long would a free fall over the whole height take? 5t² = 134. t² = 26.8. t = **5.2 s**. (In reality the cord slows you down much earlier. Luckily.)

Easy, because there was only a t². As soon as an x is there as well, you need a plan.

## Which way?

!flow Make one side 0 ; Only x²? Take the root ; Factors? Zero product ; Otherwise the formula

| Equation | Way |
| 3x² = 75 | root: x = ±5 |
| x² − 7x = 0 | take out x: 0 and 7 |
| x² − x − 12 = 0 | (x − 4)(x + 3): 4 and −3 |
| x² − 6x + 2 = 0 | doesn't factorise: complete the square or use the formula |

Don't forget the **±**. x² = 25 has two solutions. √25 has only one value: 5.

## Complete the square

The old mathematicians in Baghdad did it with real squares. x² + 6x = 16: a square x by x, and two strips 3 by x. In the corner a little square 3 by 3 is missing.

!draw 260 200 ; r 20 20 100 100 #dbeee0 ; r 120 20 40 100 #f6d8a8 ; r 20 120 100 40 #f6d8a8 ; r 120 120 40 40 #ffffff ; - 20,20 160,20 160,160 20,160 20,20 #2b2b2b 2 ; - 120,20 120,160 #2b2b2b 2 ; - 20,120 160,120 #2b2b2b 2 ; t 70 75 x² 18 ; t 140 75 3x 15 ; t 70 145 3x 15 ; t 140 145 9 15 #b33a3a | Add 9, and it's a complete square: (x + 3)²

::: x² + 6x = 16
? + 9 on both sides: x² + 6x + 9 = 25
(x + 3)² = 25
x + 3 = ±5
= x = 2 or x = −8
:::

*Half of the number in front of x, squared.* That's all. The name "algebra" comes from the title of the book by al-Khwārizmī, in which this drawing appears.

## The formula

If you complete the square with letters, you get for ax² + bx + c = 0:

**x = {−b ± √(b² − 4ac)//2a}**

::: 2x² − 5x − 4 = 0
? a = 2, b = −5, c = −4
b² − 4ac = 25 + 32 = 57
x = (5 ± √57) ÷ 4
= 3.14 or −0.64
:::

Three safety rules:

1. First **= 0**, then read off a, b, c *with their signs*.
2. (−5)² is +25. On the calculator with brackets.
3. The fraction bar goes under *everything*.

## What's under the root

D = b² − 4ac tells you beforehand what to expect.

| D | Solutions | The parabola |
| positive | 2 | cuts the axis twice |
| 0 | 1 | touches it |
| negative | 0 (real ones) | misses it |

::: When does the line y = 2x + k just touch y = x² + 3?
? x² + 3 = 2x + k → x² − 2x + (3 − k) = 0
D = 4 − 4(3 − k) = 4k − 8 = 0
= k = 2
:::

That kind of question is typical for Excellence: a letter stays in it, and you use the discriminant to *reason*.

## From a story

*A photo of 20 cm by 30 cm gets a frame of the same width all round. The frame has the same area as the photo.* (20 + 2w)(30 + 2w) = 1200. → 4w² + 100w − 600 = 0 → w² + 25w − 150 = 0 → (w + 30)(w − 5) = 0. **5 cm**. Not −30: "A width can't be negative." Write that sentence. It's worth marks.

*Two consecutive odd numbers have the product 195.* n(n + 2) = 195 → 13 and 15. Or −15 and −13! Here both of them are right.

## Check quickly

The sum of the two solutions is −{b/a}, the product {c/a}. For 2x² − 5x − 4: sum 2.5, product −2. And 3.14 − 0.64 = 2.5 ✓. Two seconds, and you know that it's right.

## Try these

1. (x − 3)² = 49
2. x² + 10x + 16 = 0
3. 3x² + 2x − 7 = 0 (2 d.p.)
4. How many solutions has x² − 4x + 5 = 0?

*Answers: 10 and −4. −2 and −8. 1.23 and −1.90. None, D = −4.*

## For families

If your teenager gets stuck, ask in this order: "Is one side zero? Is there an x in every term? Can you find two numbers?" You don't need to know the answers yourself. After that they'll see for themselves whether they need the formula. And if there are two answers: "Do both of them make sense?"
