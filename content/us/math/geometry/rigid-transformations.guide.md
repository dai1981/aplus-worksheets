## Move the paper, not the shape

Cut a triangle out of cardboard. You may push it, spin it, or flip it over. You may not bend or stretch it. Whatever you do, it is still the same triangle. That is what "rigid" means, and that is why the image is always congruent to the original.

- Push: **translation**. It needs a direction and a length.
- Flip: **reflection**. It needs a mirror line.
- Spin: **rotation**. It needs a center, an angle, and a direction.

If one of these facts is missing, your answer is not complete. "It was rotated" gets no full credit. "It was rotated 90 degrees counterclockwise about the origin" does.

## Which one was it?

Walk around the triangle from A to B to C, first in the original and then in the image.

- Do you walk the **other** way around now? Then it was flipped, so a reflection is involved.
- The same way around, and all sides still point in the old directions? Translation.
- The same way around, but the sides point somewhere else? Rotation.

This test works even when the shapes are far apart, and it needs no numbers at all.

## Rotations without a table

The rules for 90, 180, and 270 degrees are easy to mix up. Instead, turn your sheet.

::: Turn the paper
? Rotate (5, 2) by 90 degrees counterclockwise about the origin.
Mark the point. Turn the **paper** by a quarter turn counterclockwise.
Now read the position on the page as if the axes had never moved: 2 to the left, 5 up.
= (−2, 5)
:::

!geo O=0,0 -X=6,0 -Y=0,6 A=5,2 B=-2,5 OX> OY> OA OB <AOB | A(5, 2) turned by 90 degrees becomes B(−2, 5). The distance to the center stays the same.

After a quarter turn the two numbers have traded places. Only the signs are left to find, and the quadrant gives them to you. From the first quadrant you go counterclockwise to the second, where x is negative and y is positive.

| Start | 90° counterclockwise | 180° | 270° counterclockwise |
| (5, 2) | (−2, 5) | (−5, −2) | (2, −5) |
| (−3, 4) | (−4, −3) | (3, −4) | (4, 3) |
| (0, 6) | (−6, 0) | (0, −6) | (6, 0) |

After 180° the numbers do **not** trade places. Only both signs change.

## Mirrors that are not an axis

Over the x-axis or the y-axis, only one sign changes. What about the line x = 3? Count the steps to the mirror, and take the same number on the other side.

::: Count to the mirror
? Reflect (−1, 4) over the line x = 3.
From −1 to 3 there are 4 steps. Another 4 steps lead to 7.
The height does not change.
= (7, 4)
:::

The mirror line is always exactly in the middle between a point and its image. So if you must **find** the mirror, take the midpoint. A(2, 1) and A′(2, 9) have the midpoint (2, 5), and the mirror is y = 5.

Over y = x the coordinates trade places: (7, −2) becomes (−2, 7). This is the only common reflection where that happens without a sign change.

## Two moves in a row

::: First things first
? Reflect P(4, 1) over the x-axis, then translate it by (−6, 3).
Reflection: (4, −1).
Translation: (4 − 6, −1 + 3).
= (−2, 2)
:::

In the other order, you get (−2, 4) first and then (−2, −4). A different point! The order matters in general, so never tidy it up on your own.

Some combinations have a surprise:

- Two reflections over **parallel** mirrors make a translation. The shape moves twice the distance between the mirrors.
- Two reflections over **crossing** mirrors make a rotation about the crossing point, by twice the angle between them.

So reflections are the building blocks. Every rigid motion of the plane can be made from at most three of them.

## Coming back to itself

A figure has rotational symmetry if it looks the same after less than one full turn. For a regular polygon, divide 360 by the number of sides.

| Figure | Smallest turn | Mirror lines |
| equilateral triangle | 120° | 3 |
| square | 90° | 4 |
| rectangle | 180° | 2 |
| parallelogram | 180° | 0 |
| regular octagon | 45° | 8 |

The parallelogram is the famous trap. It looks as if you could fold it along a diagonal, but try it with paper: the corners do not meet.

## Why does this matter for proofs?

In modern geometry, "congruent" is **defined** with these motions: two figures are congruent if rigid motions carry one exactly onto the other. So when you say "translate A to D, turn until B lies on E, and flip if necessary", you are not playing with paper. You are giving a proof.
