## Two angles are enough

Draw a triangle with the angles 50° and 60°. Your neighbor does the same, but larger. The third angle must be 70° in both. So all angles agree, and the triangles have the same shape. This is **AA**, and it is by far the most useful shortcut.

::: Not obvious at first
? One triangle has the angles 37° and 85°. Another one has 85° and 58°. Are they similar?
Third angle of the first: 180 − 37 − 85 = 58.
Both have 37°, 58°, and 85°.
= Yes, by AA
:::

If you know no angles, use sides. Sort the sides of each triangle from short to long, and divide in this order.

::: Three ratios
? One triangle has the sides 6, 8, 11, and another one has 12, 16.5, 9. Are they similar?
Sorted: 6, 8, 11 and 9, 12, 16.5.
9 ÷ 6 = 1.5. 12 ÷ 8 = 1.5. 16.5 ÷ 11 = 1.5.
= Yes, by SSS~
:::

## Pull the triangles apart

In many pictures a small triangle sits inside a large one.

!geo A=3,6 B=0,0 C=8,0 D=2,4 E=4.67,4 [ABC] AD:4 DB:8 BC:21 DE:x AE EC | DE is parallel to BC. The triangles ADE and ABC share the angle at A.

Draw them side by side on your paper. Then the main trap disappears: the side of the large triangle is **not** 8, it is 4 + 8 = 12.

| Triangle | Left side | Bottom |
| small, ADE | 4 | x |
| large, ABC | 12 | 21 |

{4/12} = {x/21}, so x = 7. The large triangle is three times as big, and 21 ÷ 3 = 7.

## Two different proportions, one picture

There is a second way with parallel lines, and it is a different one.

- Compare **whole triangles** if the parallel sides (DE or BC) are part of the question. Then use whole sides.
- Compare only the **pieces** on the left and on the right if it is just about AD, DB, AE, and EC.

::: Pieces are enough
? DE ∥ BC, AD = 6, DB = 9, AE = 8. Find EC.
{6/9} = {8/EC}. So 6 × EC = 72.
= EC = 12
:::

::: Pieces are not enough
? DE ∥ BC, AD = 6, DB = 9, DE = 10. Find BC.
BC belongs to the whole triangle: AB = 15.
{10/BC} = {6/15}, so 6 × BC = 150.
= BC = 25
:::

If you use the pieces in the second problem, you get 15, and that looks quite reasonable. Nobody warns you. So decide first which kind it is.

## Three triangles in one

In a right triangle, drop the altitude to the hypotenuse. Suddenly there are three right triangles: the big one and two small ones. All three are similar.

!geo A=0,0 B=13,0 C=4,6 D=4,0 [ABC] AC BC AD:4 DB:9 CD:6 <ACB <CDB | The altitude is the geometric mean of the two pieces: 6 × 6 = 4 × 9.

Two rules come out of this picture.

- Altitude: CD^2 = AD × DB.
- Leg: AC^2 = AD × AB, the **piece next to the leg** times the **whole** hypotenuse.

::: Altitude
? AD = 3 and DB = 12. Find CD.
CD^2 = 3 × 12 = 36.
= 6
:::

::: Leg
? AD = 5 and DB = 15. Find AC.
AB = 20. AC^2 = 5 × 20 = 100.
= 10
:::

The rules follow from the similar triangles, so you can find them again if you forget them: in the small triangles, {CD/AD} = {DB/CD}.

## Measure without climbing

The sun is so far away that its rays are parallel. So at one moment, all upright things and their shadows form similar triangles.

::: A flagpole
? A 5 ft fence post has a shadow of 3 ft. At the same time, a flagpole has a shadow of 21 ft. How tall is it?
The flagpole's shadow is 21 ÷ 3 = 7 times as long.
= 7 × 5 = 35 ft
:::

Two conditions must hold. Both shadows are measured at the same time, and the ground is level.

If there is no sun, use a mirror. Lay it on the ground and walk back until you see the top of the building in it. The light leaves the mirror at the same angle at which it arrives, and you have two right triangles with equal angles. If your eyes are 5 ft high, you stand 4 ft behind the mirror, and the building is 60 ft in front of it, then the building is 60 ÷ 4 × 5 = 75 ft tall.

Watch the units in all of these problems. A person of 5 ft 6 in. is 5.5 ft, not 5.6.

## Similar or congruent?

Congruent triangles are similar with the factor 1. So everything that is congruent is also similar, but not the other way around. If you must prove that lengths are **equal**, you need congruence. If you must prove a **ratio** or a product like CD^2 = AD × DB, look for similar triangles.
