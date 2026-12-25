## One number for steepness

On a ghat road the board says “1 in 20”: for 20 m forward you rise 1 m. That is slope, a rise divided by a run. For the line through (x₁, y₁) and (x₂, y₂) it is m = (y₂ − y₁)/(x₂ − x₁), and it equals tan θ, where θ is the angle with the positive x-axis.

| Line | θ | m |
| rising | acute | positive |
| falling | obtuse | negative |
| horizontal | 0° | 0 |
| vertical | 90° | not defined |

“Not defined” and “zero” are opposite ends. A flat road has slope 0; a wall has none.

Start with either point, but keep the same order above and below. (y₂ − y₁)/(x₁ − x₂) turns the sign round, and that is the commonest error in the chapter.

::: Three points on a line?
? Show that A(−2, −5), B(2, 1), C(4, 4) are collinear
Slope AB = (1 + 5)/(2 + 2) = 6/4
Slope BC = (4 − 1)/(4 − 2) = 3/2
= Equal slopes and a common point B: collinear
:::

## Perpendicular: why −1?

Turn a line by a quarter turn. A step “1 to the right, m up” becomes “m to the left, 1 up”. The new slope is 1/(−m). So m₁m₂ = −1.

!fn -5 5 -5 5 1 1 2*x -x/2 o,1,2 o,-2,1 | Slope 2: 1 right, 2 up. After a quarter turn: 2 left, 1 up, slope −1/2

For any two lines the angle comes from the tangent formula of the last chapters, since θ = θ₂ − θ₁:

tan θ = |(m₂ − m₁)/(1 + m₁m₂)|

If 1 + m₁m₂ = 0 the tangent is not defined: that is the right angle again. If m₁ = m₂ the angle is 0 and the lines are parallel.

::: Two answers
? The angle between two lines is 45° and one slope is 1/2. Find the other.
|(m − 1/2)/(1 + m/2)| = 1
Case +: m − 1/2 = 1 + m/2, so m = 3
Case −: m − 1/2 = −1 − m/2, so m = −1/3
= 3 or −1/3
:::

Both are right, one line on each side. (They are perpendicular to each other. Why?)

## Four forms, one idea

Every form says: *the slope between a fixed point and (x, y) is always the same.*

| You are given | Use | 
| a point and the slope | y − y₁ = m(x − x₁) |
| slope and y-intercept c | y = mx + c |
| two points | find m first, then the first line |
| intercepts a and b | x/a + y/b = 1 |

Do not hunt for the “right” form. If you know a point and a slope, or can get them, the first row does everything.

::: Equal intercepts
? A line cuts off equal intercepts on the axes and passes through (2, 3)
x/a + y/a = 1, so x + y = a
Put in the point: 2 + 3 = a
= x + y = 5
:::

If the question says “equal in size but opposite in sign”, write x/a − y/a = 1 instead: x − y = 2 − 3 = −1.

::: The perpendicular bisector
? Of the segment joining (3, 4) and (−1, 2)
Middle: (1, 3)
Slope of the segment: (4 − 2)/(3 + 1) = 1/2, so the new slope is −2
y − 3 = −2(x − 1)
= 2x + y = 5
:::

A quick control: both end points must be equally far from every point of the bisector. Take (0, 5): the squares of the distances are 9 + 1 = 10 and 1 + 9 = 10.

## Distance of a point from a line: the derivation

Let the line Ax + By + C = 0 cut the axes at Q(−C/A, 0) and R(0, −C/B), and let P be (x₁, y₁). Look at the triangle PQR and calculate its area twice.

::: Two ways to the same area
? Let d be the distance from P to QR
Area = (1/2) × QR × d
QR = √(C²/A² + C²/B²) = |C/(AB)| √(A² + B²)
Area from the coordinates = (1/2)|C/(AB)| |Ax₁ + By₁ + C|
Put them equal; (1/2)|C/(AB)| goes out on both sides
= d = |Ax₁ + By₁ + C| ÷ √(A² + B²)
:::

Read the result: *put the point into the line, divide by the length of (A, B)*. If the point lies on the line, the top is 0, as it must be.

::: Distance between parallel lines
? 3x − 4y + 7 = 0 and 3x − 4y + 5 = 0
Same A and B, so only C differs: d = |C₁ − C₂| ÷ √(A² + B²)
|7 − 5| ÷ √(9 + 16)
= 2/5
:::

Before using it, the coefficients must be made alike. With 6x − 8y + 10 = 0 you would first divide by 2.

## A line in the real world

::: The milkman
? A dairy owner sells 980 litres a week at ₹14 a litre and 1220 litres at ₹16. If the relation is linear, how much can he sell at ₹17?
Slope: (1220 − 980)/(16 − 14) = 120 litres per rupee
From ₹16 to ₹17 it is one more step: 1220 + 120
= 1340 litres a week
:::

(It is the textbook’s dairy. In a real market a higher price rarely sells more; here the line describes what the owner is *ready to supply*.)

The summative paper of 2026–27 covers slope, angle, these forms and the distance of a point from a line. The normal form and general reduction are formative.

## One picture, six facts

Draw the triangle with corners (0, 0), (6, 0) and (2, 4) on graph paper. Find the three slopes, the three equations and the height on each side with the distance formula. Then measure the heights with a ruler. If all three agree to the millimetre, you have revised the chapter in one evening.
