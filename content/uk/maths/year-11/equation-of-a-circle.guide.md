## A line and a rule

"All the points exactly 5 away from the origin." That’s a circle. How do you say it with x and y?

From (0, 0) to (x, y): x along, y up. The distance is the hypotenuse. So

**x² + y² = 5²**

It’s nothing but Pythagoras. Each point on the circle has its own little triangle.

!draw 430 210 ; - 15,105 215,105 K 1.5 ; - 115,5 115,205 K 1.5 ; o 115 105 85 H+G ; - 115,105 166,37 O 3 ; - 115,105 166,105 B 3 ; - 166,105 166,37 R 3 ; o 166 37 5 K ; t 198 32 "(x, y)" 15 ; t 142 122 "x" 17 B ; t 180 76 "y" 17 R ; t 132 66 "5" 17 O ; t 325 85 "x² + y² = 25" 18 ; t 325 115 "radius 5, not 25!" 15 R | A circle is made of right-angled triangles.

## Radius: take the root

| Equation | Radius |
| x² + y² = 64 | 8 |
| x² + y² = 20 | √20 = 2√5 |
| x² + y² = 0.49 | 0.7 |
| 3x² + 3y² = 48 | 4 (first ÷ 3) |

::: Inside or outside?
? Where are (6, 7), (−2, 9) and (−9, 2), if x² + y² = 85?
36 + 49 = 85. 4 + 81 = 85. 81 + 4 = 85.
= All three are *on* the circle
:::

If you get more than 85, the point is outside. Less: inside.

How many points with whole numbers does this circle have? With 6 and 7, and with 2 and 9, in either order and with every sign: 8 + 8 = **16**. Try to find them all in a sketch.

## The tangent, in four steps

You need two things you already know: the tangent is perpendicular to the radius, and for perpendicular lines you flip the gradient and change the sign.

::: A tangent
? Find the tangent to x² + y² = 40 at (6, 2).
1. Radius: gradient {2/6} = {1/3}
2. Tangent: −3
3. y = −3x + c goes through (6, 2): 2 = −18 + c, so c = 20
4. Write it down.
= y = −3x + 20
:::

Is that possible? The point is at the right, slightly above the axis. There the circle is nearly vertical and goes down. A steep negative gradient fits ✓.

**A shortcut to check with:** at (a, b) the tangent is ax + by = r². Here 6x + 2y = 40, and divided by 2: 3x + y = 20 ✓. Why? The gradient is −{a//b}, and the point itself has to fit: a² + b² = r².

::: A triangle
? This tangent, the x-axis and the y-axis make a triangle. How large is it?
On the y-axis: 20. On the x-axis: 0 = −3x + 20, so {20/3}
{1/2} × 20 × {20/3}
= {200/3}, about 66.7
:::

## Special places

At (r, 0) the radius is horizontal. The tangent is vertical: **x = r**. It has no gradient, so the four steps don’t work. At (0, r) it’s y = r.

## A line meets a circle

Two times, once or never. Put the line into the circle’s equation, and you get a quadratic.

::: Where?
? Where does y = x + 1 cut the circle x² + y² = 25?
x² + (x + 1)² = 25
2x² + 2x − 24 = 0, so x² + x − 12 = 0
(x + 4)(x − 3) = 0
= (−4, −3) and (3, 4)
:::

Don’t forget the y values! And take them from the *line*. If you put x = 3 into the circle, you’d get y = ±4, and only one of them is right.

::: Does it touch?
? Is x + y = 10 a tangent to x² + y² = 50?
x² + (10 − x)² = 50
2x² − 20x + 50 = 0, so (x − 5)² = 0
One solution!
= Yes, at (5, 5)
:::

## Not on the grid?

x² + y² = r² always has its centre at (0, 0). At A level it may move: (x − 3)² + (y + 1)² = 16 has its centre at (3, −1). It’s the same translation as with graphs: inside the brackets the signs are the other way round.

## Is it a function?

For x = 3 there are *two* values of y: 4 and −4. A function may only have one. So a graphic calculator needs two halves: y = √(25 − x²) for the top, and y = −√(25 − x²) for the bottom.

## Where am I?

A phone mast knows how far away your phone is, but not in which direction. So you could be anywhere on a circle. A second mast gives a second circle, and they cross at two points. The third mast decides. GPS does the same with satellites, only with spheres.

::: Two masts
? One mast is at (0, 0). Your phone is 13 km away from it, and you’re on a road with the equation x = 5. Where can you be?
25 + y² = 169, so y² = 144
= At (5, 12) or (5, −12)
:::

And there it is again: always *two*. If your answer has just one, look for its twin.
