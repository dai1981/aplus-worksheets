## How far does the signal reach?

A phone mast stands at the point (0, 0) on a map marked in kilometres. Its signal reaches 13 km in every direction. Is a farmhouse at (5, 11) covered? What about one at (9, 10)?

You could draw it. Or you could think about Pythagoras. The distance from the origin to (x, y) is √(x^2 + y^2). The edge of the signal is where that distance is exactly 13:

x^2 + y^2 = 13^2 = 169

That is all the equation of a circle is: **a distance that stays the same**.

| Put the point into x^2 + y^2 | Compare with r^2 = 169 | Where |
| (5, 11): 25 + 121 = 146 | less | inside |
| (5, 12): 25 + 144 = 169 | equal | on the circle |
| (9, 10): 81 + 100 = 181 | more | outside |

You never need the square root, as long as you compare with r^2.

## r is not the number on the right

In x^2 + y^2 = 40 the radius is √40, or 2√10. It is not 40, and it is not 20. Many slips come from this one line, so write “r^2 = 40” before anything else.

The left side must be exactly x^2 + y^2. If you see 4x^2 + 4y^2 = 100, divide by 4 first. The radius is 5.

::: From a point to an equation
? A circle with centre (0, 0) passes through (−3, 7). Find its equation.
r^2 = (−3)^2 + 7^2 = 9 + 49
= x^2 + y^2 = 58
:::

## A road through the circle

A straight road runs along the line y = x + 17. Along which part of it do you have a signal? The road and the circle meet where both equations are true.

::: Line and circle
? Find where y = x + 17 meets x^2 + y^2 = 169.
Replace y: x^2 + (x + 17)^2 = 169
2x^2 + 34x + 289 = 169
2x^2 + 34x + 120 = 0, so x^2 + 17x + 60 = 0
(x + 5)(x + 12) = 0
Put both into the **line**: x = −5 gives 12, and x = −12 gives 5.
= (−5, 12) and (−12, 5)
:::

The covered part is 7 across and 7 up, so its length is √98, or just under 10 km.

What if the quadratic has only one root? Then the line touches the circle: it is a **tangent**. No real root means the road never gets a signal.

| Roots of the quadratic | Picture |
| two | line cuts the circle |
| one, repeated | tangent |
| none | line misses |

## Tangents

A tangent is perpendicular to the radius at the point of contact. So take the slope of the radius, turn it upside down and change the sign.

::: Tangent at a point
? Find the equation of the tangent to x^2 + y^2 = 169 at (5, 12).
Slope of the radius: {12/5}
Slope of the tangent: −{5/12}
y − 12 = −{5/12}(x − 5)
12y − 144 = −5x + 25
= 5x + 12y = 169
:::

Look at the answer: the 5, the 12 and the 169 are all there. For a circle with its centre at the origin, the tangent at (a, b) is always ax + by = r^2. That is a splendid way to check yourself, but show the slopes in your working.

## Moving the mast

If the mast stands at (h, k), measure the distance from there:

(x − h)^2 + (y − k)^2 = r^2

Note the minus signs. A circle written as (x + 2)^2 + (y − 5)^2 = 9 has its centre at (−2, 5) and radius 3. Read off the numbers that make each bracket zero.

At Ordinary Level you need this form, and line-and-circle questions with the centre at (0, 0). At Higher Level the centre may be anywhere, and there is a third form, x^2 + y^2 + 2gx + 2fy + c = 0. You will find it on the Sixth Year page.

## A circle is not a function

For x = 5 there are two points on our circle: 12 above and 12 below. One input, two outputs. If you solve for y you get two halves, y = √(169 − x^2) for the top and the same with a minus for the bottom. A graphing app that only takes “y = …” needs both.

## Check yourself

1. Does (−6, 8) lie on x^2 + y^2 = 100?
2. Find the points where y = 2x meets x^2 + y^2 = 45.
3. Write down the tangent to x^2 + y^2 = 25 at (3, −4).

*Answers: 1. Yes, 36 + 64. 2. 5x^2 is 45, so (3, 6) and (−3, −6). 3. 3x − 4y = 25.*
