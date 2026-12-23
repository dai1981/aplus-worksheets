## Why a ratio belongs to an angle

Draw a right triangle with an angle of 30°. Make it small or as large as a house: all these triangles have the same angles, so they are similar, and their sides have the same ratio. For 30°, the opposite side is always half of the hypotenuse.

Somebody has stored this ratio for every angle, and your calculator knows the list. sin 30° = 0.5 simply means: "At 30 degrees, opposite divided by hypotenuse is always 0.5."

## The names move with the angle

The hypotenuse never changes. But "opposite" and "adjacent" depend on where you stand. Stand in the angle θ. The side that you look at across the triangle is opposite. The side at your feet that is not the hypotenuse is adjacent.

!geo A=0,0 B=4,0 C=4,3 [ABC] AB:4 BC:3 AC:5 <BAC:A <ACB:C <CBA | From A, the side 3 is opposite. From C, the side 4 is opposite.

| | from A | from C |
| sin | {3/5} | {4/5} |
| cos | {4/5} | {3/5} |
| tan | {3/4} | {4/3} |

Look at the first two rows: sin A = cos C. This is always so, because A and C are complementary. sin 20° = cos 70°, and sin 35° = cos 55°. The "co" in cosine stands for "complement".

## Three questions before you calculate

1. Which side do I **know**?
2. Which side do I **want**?
3. Which ratio contains exactly these two?

The third side does not matter, so ignore it.

::: Unknown on top
? The angle is 38°, the hypotenuse is 20 cm. Find the adjacent side.
I know H and want A, so take cos.
cos 38° = {A/20}, so A = 20 × cos 38°.
= about 15.8 cm
:::

::: Unknown at the bottom
? The angle is 38°, the opposite side is 9 cm. Find the hypotenuse.
I know O and want H, so take sin.
sin 38° = {9/H}, so H = 9 ÷ sin 38°.
= about 14.6 cm
:::

Multiply or divide? If you are not sure, use common sense. The hypotenuse is the longest side. In the second example it must be more than 9. Multiplying would give 5.5, and that cannot be.

## Backward: from the sides to the angle

sin takes an angle and gives a ratio. sin^(−1) takes a ratio and gives the angle. The small −1 is not an exponent here. It means "the way back".

::: Find the angle
? The opposite side is 5 m and the adjacent side is 12 m.
tan θ = 5 ÷ 12.
θ = tan^(−1)(5 ÷ 12).
= about 22.6°
:::

Is it plausible? If the opposite side is shorter than the adjacent one, the angle must be smaller than 45°. Yes.

If your calculator says "error" for sin^(−1)(12 ÷ 5), it is right. The sine can never be greater than 1, because the hypotenuse is the longest side. You turned the fraction upside down.

And one more thing before every test: type sin 30. If you do not see 0.5, your calculator is not set to degrees.

## Values you should know without a calculator

They come from two pictures: half a square, and half an equilateral triangle.

| Angle | sin | cos | tan |
| 30° | {1/2} | {√3//2} | {√3//3} |
| 45° | {√2//2} | {√2//2} | 1 |
| 60° | {√3//2} | {1/2} | √3 |

Read down the sine column, and it grows. Read down the cosine column, and it is the same list backward.

## From the story to the triangle

- **Angle of elevation**: you look up, measured from the level line.
- **Angle of depression**: you look down, also measured from the level line, **not** from the wall. It is equal to the angle at the bottom, because the two level lines are parallel.

::: From a lighthouse
? From the top of a lighthouse, 40 m above the water, you see a boat at an angle of depression of 18°. How far is the boat from the foot of the lighthouse?
The angle at the boat is also 18°. Opposite: 40. Wanted: adjacent.
tan 18° = {40/A}, so A = 40 ÷ tan 18°.
= about 123 m
:::

::: Do not forget your own height
? You stand 30 m from a tree and see its top at 35°. Your eyes are 1.6 m above the ground. How tall is the tree?
30 × tan 35° = 21.0. This is only the part above your eyes.
= about 22.6 m
:::

## Slopes in daily life

A ramp for wheelchairs may rise 1 inch for every 12 inches of length on the ground. tan θ = {1/12}, so its angle is only 4.8°. A steep road sign says 10 percent. That is tan θ = 0.10, an angle of 5.7°. A normal staircase has about 35°. So the angles that feel steep under our feet are surprisingly small numbers.
