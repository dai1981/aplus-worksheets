## Who is on the circle?

A circle is a club with one rule: every member has the distance r from the center. The equation is the test at the door.

Take the center (0, 0) and the radius 5. Is (3, 4) a member? 9 + 16 = 25, yes. Is (2, 4)? 4 + 16 = 20, no. It is even inside, because 20 is less than 25.

So x^2 + y^2 = 25 is just the Pythagorean theorem, and that is why the right side is r^2 and not r.

!geo O=0,0 -X=3,0 P=3,4 (O:5 OX:3 XP:4 OP:5 <OXP | The point (3, 4) is 5 units away from the center.

## Move the center

If the center is (2, −1), you do not measure from zero any more. You measure from 2 and from −1. The horizontal distance is x − 2, and the vertical one is y − (−1), which is y + 1.

(x − 2)^2 + (y + 1)^2 = r^2

This works for every circle. Let the center be (h, k), and let (x, y) be any point on the edge. Go from one to the other along a right triangle: x − h across and y − k up. The hypotenuse is the radius. So (x − h)^2 + (y − k)^2 = r^2, and that is the whole derivation.

That explains the signs that seem to be "wrong". To read the center, ask: which number makes the parentheses **zero**?

| Equation | Center | Radius |
| (x − 6)^2 + (y − 2)^2 = 49 | (6, 2) | 7 |
| (x + 3)^2 + (y − 8)^2 = 1 | (−3, 8) | 1 |
| x^2 + (y + 5)^2 = 20 | (0, −5) | 2√5 |

Do not halve the right side. For 49 you need the number that gives 49 when squared.

## Writing the equation

You always need two things: the center and r^2. Sometimes they are hidden.

::: Center and one point
? The center is (−2, 3), and the circle goes through (1, 7). Write its equation.
The point is 3 to the right and 4 up from the center.
r^2 = 9 + 16 = 25. You do not need r itself.
= (x + 2)^2 + (y − 3)^2 = 25
:::

::: Two ends of a diameter
? A diameter goes from (−4, 1) to (6, 5). Write the equation.
Center: the midpoint, (1, 3).
From the center to (6, 5): 5 and 2, so r^2 = 25 + 4 = 29.
= (x − 1)^2 + (y − 3)^2 = 29
:::

In the second problem, many people use the whole diameter as the radius. Then r^2 becomes four times too large.

::: It touches an axis
? The center is (4, −3), and the circle touches the x-axis. Write the equation.
The x-axis is 3 units away from the center. So r = 3.
= (x − 4)^2 + (y + 3)^2 = 9
:::

For the y-axis it would be r = 4. A small sketch decides it.

## When everything is mixed up

x^2 + y^2 − 8x + 2y − 8 = 0 is a circle, too. But you cannot see its center. Sort, and then complete two squares.

1. Put the x-terms together, the y-terms together, and the number on the other side.
2. Take **half** of the number in front of x, and square it. The same for y.
3. Add both squares on **both** sides.
4. Write the left side as two squares.

::: Two squares
? Find the center and the radius of x^2 + y^2 − 8x + 2y − 8 = 0.
x^2 − 8x + ☐ + y^2 + 2y + ☐ = 8.
Half of −8 is −4, squared 16. Half of 2 is 1, squared 1.
x^2 − 8x + 16 + y^2 + 2y + 1 = 8 + 16 + 1.
(x − 4)^2 + (y + 1)^2 = 25.
= center (4, −1), radius 5
:::

Step 3 is where most points are lost. Whatever you add on the left must also be added on the right, both numbers.

Check with a member of the club. 5 to the right of (4, −1) is (9, −1). In the original equation: 81 + 1 − 72 − 2 − 8 = 0. It works.

Not every such equation is a circle. If the right side is 0 at the end, only one point is left, the center. If it is negative, there is no point at all.

## Inside, on, or outside

Put the point into the left side and compare with r^2.

- less than r^2: inside
- equal: on the circle
- more than r^2: outside

::: Can you hear the station?
? A radio tower at (3, −2) reaches 13 miles. Do you hear it at (−7, 7)?
From −7 to 3: 10. From 7 to −2: 9.
100 + 81 = 181, and 13^2 = 169.
= No. You are a little too far away, about 13.5 miles.
:::

"All places that can hear the station" is (x − 3)^2 + (y + 2)^2 ≤ 169. With "≤" the equation of a circle becomes a filled disk.

## Circle meets line

Where does the line y = x + 1 cross the circle x^2 + y^2 = 25? Replace y by x + 1: x^2 + x^2 + 2x + 1 = 25, so x^2 + x − 12 = 0 and (x + 4)(x − 3) = 0. The points are (3, 4) and (−4, −3). A line can cross a circle twice, touch it once, or miss it. The quadratic equation tells you which: two solutions, one, or none.
