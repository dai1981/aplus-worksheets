## Every solid hides flat triangles

No new formula is needed in this chapter. The difficulty is in the drawing: in the picture of a box, right angles do not look right. So the method is always the same:

1. Find a triangle that contains what you want.
2. Decide where its right angle is, by thinking, not by looking.
3. **Draw this triangle again, flat, next to the solid.**
4. Use Pythagoras, SOH CAH TOA, the sine or the cosine rule.

## The longest stick

::: Space diagonal
? What is the longest umbrella that fits into a box of 60 cm by 45 cm by 32 cm?
Diagonal of the base: √(60^2 + 45^2) = 75
Upright triangle: √(75^2 + 32^2)
√6649
= 81.5 cm (3 s.f.)
:::

In one step: d = √(l^2 + b^2 + h^2). Pythagoras used twice.

!draw 340 200 ; - 50,150 210,150 K 3 ; - 210,150 270,110 K 3 ; ~ 50,150 110,110 K 2 ; ~ 110,110 270,110 K 2 ; - 50,150 50,70 K 3 ; - 210,150 210,70 K 3 ; - 270,110 270,30 K 3 ; ~ 110,110 110,30 K 2 ; - 50,70 210,70 K 3 ; - 210,70 270,30 K 3 ; - 50,70 110,30 K 3 ; - 110,30 270,30 K 3 ; - 50,150 270,110 B 3.5 ; - 50,150 270,30 R 3.5 ; t 40 164 "A" 16 ; t 284 118 "C" 16 ; t 284 26 "G" 16 ; t 170 122 "75" 14 B ; t 160 84 "?" 17 R | AC lies on the floor, CG stands upright on it. The right angle is at C.

## Angle between a line and a plane

Let light shine from straight above. The **shadow** of the line on the floor is its projection. The angle between the line and its shadow is the angle between the line and the plane.

::: In the box above
? Find the angle between AG and the base.
Shadow of AG: AC
tan ∠GAC = {32/75}
= 23.1° (1 d.p.)
:::

Why the shadow? Because of all lines on the floor through A, it makes the **smallest** angle with AG.

## Pyramids

In a right pyramid the top stands above the centre of the base. There are two useful triangles, and they are not the same:

- height, half **diagonal**, slant **edge**
- height, half **side**, slant **height** of a face

::: Both triangles
? A pyramid has a square base of 10 cm and slant edges of 13 cm. Find its height, and the angle between a side face and the base.
Half diagonal: 5√2. Height: √(169 − 50) = √119 = 10.91
Half side: 5. tan θ = {10.91/5}
= 10.9 cm and 65.4° (1 d.p.)
:::

The angle between a face and the base is measured at the **middle** of an edge, where both lines are perpendicular to that edge.

## Towers and bearings

Ground plan (flat, seen from above) and side view (upright): keep the two apart.

::: Two observers
? A mast MT stands on level ground. From A, due south of M, the elevation of T is 38°. From B, due east of M, it is 25°. The mast is 45 m high. How far apart are A and B?
AM = {45//tan 38°} = 57.60, BM = {45//tan 25°} = 96.50
In the ground plan ∠AMB = 90°
√(57.60^2 + 96.50^2)
= 112 m (3 s.f.)
:::

::: No right angle on the ground
? P, Q and the foot F of a tower are on level ground. PF = 80 m, QF = 110 m, ∠PFQ = 72°. The elevation from P is 31°. Find the elevation from Q and the distance PQ.
Height: 80 tan 31° = 48.07 m
tan = {48.07/110}, 23.6°
PQ^2 = 80^2 + 110^2 − 2 × 80 × 110 cos 72°
= 23.6° and PQ = 114 m (3 s.f.)
:::

## Greatest elevation along a path

Walking from P to Q, you see the top of the tower under the greatest angle where you are nearest to F: at the foot X of the perpendicular from F to PQ.

::: Continue
? Find this greatest angle.
Area of PFQ: {1/2} × 80 × 110 sin 72° = 4184.6
PQ = 114.29, FX = 2 × 4184.6 ÷ 114.29 = 73.23
tan = {48.07/73.23}
= 33.3° (1 d.p.)
:::

## Shortest way over the surface

An ant does not fly. Unfold the solid and draw a straight line.

::: Ant on a box
? An ant walks from one corner of a cube with side 10 cm to the opposite corner, on the surface. How far is it at least?
Unfold two faces: a rectangle of 20 by 10
√(400 + 100)
= 22.4 cm (3 s.f.)
:::

## Keep the accuracy

Do not round intermediate results to 3 significant figures. Keep them in the calculator (Ans, or the memories A, B, C). Rounding twice is the most common reason for a lost last mark.

## Common mistakes

1. Right angle placed where it looks right in the slanted picture
2. Half side and half diagonal mixed up
3. Angle with the vertical edge given instead of that with the base

## Check yourself

1. Find the space diagonal of a cube with side 6 cm.
2. Which angle does it make with the base?
3. A cone has a slant height of 17 cm and a radius of 8 cm. Find the angle between the slant height and the base.

*(1: 10.4 cm. 2: tan θ = {6//6√2}, 35.3°. 3: cos θ = {8/17}, 61.9°)*
