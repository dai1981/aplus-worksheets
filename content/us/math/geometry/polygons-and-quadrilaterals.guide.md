## Walk once around

Imagine a walk around a park with n corners. At each corner you turn a little. When you are back at the start and look in the old direction, you have made one full turn: 360 degrees. It does not matter how many corners there were. That is why the **exterior** angles always add up to 360°.

For the **interior** angles, cut the polygon into triangles from one corner.

| Sides | Triangles | Interior sum | One angle, if regular |
| 4 | 2 | 360° | 90° |
| 5 | 3 | 540° | 108° |
| 6 | 4 | 720° | 120° |
| 8 | 6 | 1,080° | 135° |
| 12 | 10 | 1,800° | 150° |

::: One angle is missing
? A pentagon has the angles 95°, 120°, 104°, 88°, and x°. Find x.
Sum: (5 − 2) × 180 = 540.
95 + 120 + 104 + 88 = 407.
= x = 133
:::

## Regular polygons: take the back door

With regular polygons, start with the **exterior** angle. It is the easiest number in the whole figure: 360 ÷ n.

::: How many sides?
? Each interior angle of a regular polygon is 162°. How many sides does it have?
Exterior angle: 180 − 162 = 18.
360 ÷ 18 = 20.
= 20 sides
:::

You could solve (n − 2) × 180 ÷ n = 162 instead. It is correct, but it takes three times as long.

Can a regular polygon have interior angles of 130°? The exterior angle would be 50°, and 360 ÷ 50 is not a whole number. So no.

## A family tree

Quadrilaterals inherit from their parents. A rectangle can do everything that a parallelogram can, plus something of its own.

| Figure | Has everything of | And also |
| parallelogram | | opposite sides equal, opposite angles equal, diagonals bisect each other |
| rectangle | parallelogram | four right angles, diagonals **equal** |
| rhombus | parallelogram | four equal sides, diagonals **perpendicular**, and they bisect the angles |
| square | rectangle and rhombus | all of it together |

So "Every square is a rectangle" is true, and "Every rectangle is a square" is false. The child has all the properties of the parent, but the parent does not have those of the child.

Trapezoids and kites are not in this family, because they do not have two pairs of parallel sides.

## Which parts are equal, which add to 180?

In a parallelogram, there are only two kinds of angles. Opposite ones are equal, and neighbors add up to 180.

::: Neighbors
? In parallelogram ABCD, ∠A = (4x + 10)° and ∠B = (6x − 20)°. Find ∠C.
A and B are neighbors: 10x − 10 = 180, so x = 19.
∠A = 86. C is opposite A.
= ∠C = 86°
:::

The letters go around the figure. So A and B are neighbors, and A and C are opposite. You can decide this from the name alone.

::: Diagonals of a rectangle
? In rectangle ABCD, the diagonals meet at E. AE = 3x + 1 and BD = 8x − 6. How long is AC?
AE is only **half** of a diagonal: 2(3x + 1) = 8x − 6.
6x + 2 = 8x − 6, so x = 4.
= AC = BD = 26
:::

::: Diagonals of a rhombus
? The diagonals of a rhombus are 10 and 24. How long is one side?
They cut each other in half, at a right angle: legs of 5 and 12.
5^2 + 12^2 = 169.
= 13
:::

!geo A=0,2.5 B=6,0 C=12,2.5 D=6,5 E=6,2.5 [ABCD] AB BC CD DA AC BD <BEC | The diagonals cut a rhombus into four congruent right triangles.

### Why are the opposite sides equal?

"Parallelogram" only promises that the sides are **parallel**. That they are also equal has to be proved. One diagonal is enough.

!geo A=0,0 B=6,0 C=8,3.5 D=2,3.5 [ABCD] AB BC CD DA ~AC <BAC:1 <DCA:1 <ACB:2 <CAD:2 | The diagonal AC cuts the parallelogram into two triangles.

1. AB ∥ CD, so the angles marked 1 are equal (alternate interior angles).
2. BC ∥ AD, so the angles marked 2 are equal, for the same reason.
3. AC belongs to both triangles.
4. Angle, side, angle: the triangles ABC and CDA are congruent (ASA).

Everything else falls out of this: AB = CD and BC = DA, and also ∠B = ∠D. With the second diagonal, you can show in the same way that the diagonals bisect each other.

## Trapezoid: the middle line

The midsegment of a trapezoid is the **average** of the two parallel sides. With bases 9 and 15, it is 12.

::: Work backward
? The midsegment is 20, and one base is 13. How long is the other base?
Both bases together are 2 × 20 = 40.
= 27
:::

Do you see the connection to triangles? If the upper base shrinks to a point, its length is 0, and the average is half of the lower base. The midsegment of a triangle is a special case.

In a trapezoid, two angles on the same **leg** add up to 180°, because the bases are parallel. In an isosceles trapezoid, the two angles on the same **base** are also equal, and so are the diagonals.

## A kite is a mirror picture

Fold a kite along its axis, and the halves match. From this picture everything follows: the diagonals are perpendicular, only **one** of them is cut in half, and only **one** pair of opposite angles is equal, the pair at the two ends of the diagonal that is cut in half.

## How to prove that it is a parallelogram

Any one of these is enough.

- Both pairs of opposite sides are parallel.
- Both pairs of opposite sides are equal.
- **One** pair of opposite sides is parallel **and** equal.
- Both pairs of opposite angles are equal.
- The diagonals bisect each other.

Not enough: one pair is parallel and the *other* pair is equal. An isosceles trapezoid does that too. And to show that a parallelogram is a rectangle, one right angle will do, because the other three follow.
