## Where was the earthquake?

A seismograph cannot tell you the direction an earthquake came from. It tells you only **how far away** it was, from the gap between the fast waves and the slow ones. So one station gives you a circle. Two stations give two circles, which cross in two points. The third decides.

::: Three stations
? Station A at (0, 0) says 5 units, B at (6, 0) says 5 units, C at (3, −2) says 6 units. Where was it?
A: x^2 + y^2 = 25
B: (x − 6)^2 + y^2 = 25
Subtract B from A: 12x − 36 = 0, so x = 3
Then y^2 = 16, so y = 4 or y = −4
C: from (3, −2) to (3, 4) is 6. To (3, −4) it is only 2.
= At (3, 4)
:::

!draw 380 290 ; c B 3 "M30 170A100 100 0 0 1 230 170A100 100 0 0 1 30 170" ; c G 3 "M150 170A100 100 0 0 1 350 170A100 100 0 0 1 150 170" ; c O 3 "M70 210A120 120 0 0 1 310 210" ; o 130 170 4 K ; o 250 170 4 K ; o 190 210 4 K ; t 116 188 "A" 15 ; t 266 188 "B" 15 ; t 190 232 "C" 15 ; o 190 90 6 O ; t 190 74 "here" 14 O | One circle for each station (only part of the big one, round C, is drawn)

Subtracting two circles gives a **line**: the squares disappear. This is the line through the two crossing points, and it is a good trick to remember.

## Two ways of writing a circle

(x − h)^2 + (y − k)^2 = r^2 shows you the centre and the radius. Multiply it out and they are hidden:

x^2 + y^2 + 2gx + 2fy + c = 0, with centre (−g, −f) and radius √(g^2 + f^2 − c)

::: Unpack it
? Find the centre and radius of x^2 + y^2 − 4x + 6y − 12 = 0.
2g = −4, so g = −2. 2f = 6, so f = 3. c = −12
Centre: change the signs, (2, −3)
Radius: √(4 + 9 + 12) = √25
= Centre (2, −3), radius 5
:::

Three things go wrong: not halving, not changing the signs, and turning −c with c = −12 into −12. If g^2 + f^2 − c is negative, there is no such circle.

Three points give you three equations in g, f and c. At Ordinary Level you need only the first form.

## Three questions about a line and a circle

Everything depends on one distance: from the **centre** to the **line**.

| Distance d | The line |
| d < r | cuts the circle twice |
| d = r | is a tangent |
| d > r | misses it |

d = {|ax_1 + by_1 + c|//√(a^2 + b^2)}

The formula is in the booklet. The line must first be written as ax + by + c = 0, with everything on one side.

::: Does it touch?
? Is 3x + 4y − 10 = 0 a tangent to the circle with centre (6, 3) and radius 4?
|18 + 12 − 10| ÷ √(9 + 16) = 20 ÷ 5 = 4
= Yes: the distance is equal to the radius
:::

You could also substitute the line into the circle and look for equal roots. That works, but it takes five times as long.

## The tangent at a given point

The tangent is at right angles to the radius. So take the slope of the radius, turn it upside down and change the sign.

::: At (6, 0)
? Find the tangent to the circle above, with centre (2, −3), at the point (6, 0).
Slope of the radius: 3 ÷ 4
Slope of the tangent: −{4/3}
y − 0 = −{4/3}(x − 6)
= 4x + 3y − 24 = 0
:::

## The angle between two lines

tan θ = ±{m_1 − m_2//1 + m_1m_2}. For slopes 3 and {1/2} this is 2.5 ÷ 2.5, or 1, so the lines meet at 45°. If 1 + m_1m_2 is 0, you cannot divide, and that tells you something too: the lines are perpendicular.

## Two circles

Compare the distance between the centres with the radii. If it is equal to r_1 + r_2, they touch from outside. If it is equal to the difference, one touches the other from inside. The same picture explains gears and why a coin can roll inside a ring.

A sketch is not optional in this chapter. Half the questions have a short cut that you can see only in the picture: a circle that touches both axes, for instance, has centre (r, r), and one letter is enough for the lot.

## Check yourself

1. Find the centre and radius of x^2 + y^2 + 10x − 2y + 1 = 0.
2. How far is the origin from 5x − 12y + 39 = 0?
3. A circle in the first quadrant touches both axes and has radius 3. Write its equation.

*Answers: 1. (−5, 1), radius 5. 2. 3. 3. (x − 3)^2 + (y − 3)^2 = 9.*
