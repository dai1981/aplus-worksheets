## Two ways to describe a place

"Go 3 blocks east and 4 blocks north." Or: "Go 5 blocks in this direction, at 53°." Both lead to the same place. The first one is the form a + bi. The second one is the **polar form**: a distance r and an angle θ.

Why learn another form? Because each of them is good at something else.

| | a + bi | r and θ |
| Add, subtract | easy | terrible |
| Multiply, divide | work | easy |
| High powers | terrible | easy |

## There and back

!geo O=0,0 -X=5,0 -Q=3,0 -Z=3,4 OX> OZ:r ZQ:b OQ:a <QOZ:θ <OQZ | Right leg a = r cos θ, upright leg b = r sin θ.

From a and b to r and θ: Pythagoras for the length, tangent for the angle. And then the most important step: **look where the point is.**

::: On the left side
? Write z = −5 + 5i in polar form.
r = √(25 + 25) = 5√2.
Reference angle: tan^(−1)({5/5}) = 45°.
Left and above: 180° − 45° = 135°.
= 5√2(cos 135° + i sin 135°)
:::

The calculator alone would say −45°, and this is the opposite direction. It cannot know whether the minus was on the top or on the bottom.

The other way is easier. Just calculate the two values.

::: Back to a + bi
? Write 8(cos 300° + i sin 300°) as a + bi.
cos 300° = {1/2} and sin 300° = −{√3//2}.
= 4 − 4√3i
:::

Points on the axes need no calculation at all. −6 has the length 6 and points to the left: 6(cos 180° + i sin 180°). And 2i is 2(cos 90° + i sin 90°). Note that r is never negative. The −6 hides its minus in the angle.

## Multiplying means turning and stretching

This is the reason for the whole chapter.

**Lengths are multiplied. Angles are added.**

::: Two at a time
? Multiply 3(cos 40° + i sin 40°) by 2(cos 110° + i sin 110°).
3 × 2 = 6, and 40° + 110° = 150°.
= 6(cos 150° + i sin 150°)
:::

Where does it come from? Multiply (cos A + i sin A)(cos B + i sin B) with FOIL. The part without i is cos A cos B − sin A sin B, and that is cos(A + B). The part with i is sin(A + B). The sum formulas are hidden inside.

Test it with i × i. Both have the length 1 and the angle 90°. The product has the length 1 and the angle 180°. That is −1. So i^2 = −1 is not an arbitrary rule. It says: a quarter turn and another quarter turn make a half turn.

For division: divide the lengths, and **subtract** the angles. If the result is negative or larger than 360°, add or subtract a full turn.

## High powers: De Moivre

If you multiply a number by itself n times, its length is multiplied n times, and its angle is added n times.

::: Without De Moivre, this takes an hour
? Find (1 + i)^(10).
r = √2, θ = 45°.
(√2)^(10) is 2^5 = 32. And 10 × 45° = 450°, the same direction as 90°.
32(cos 90° + i sin 90°).
= 32i
:::

Two slips are typical here. The length is raised to the power, and **not** multiplied by it. The angle is multiplied, and not raised. And (√2)^(10) is not 10√2.

::: A number with length 1
? Find ({1/2} + {√3//2}i)^(20).
r = 1, θ = 60°. 1^(20) = 1, and 20 × 60° = 1,200° = 120° after three turns.
= −{1/2} + {√3//2}i
:::

Numbers with the length 1 never leave the circle. They only walk around.

## Roots: a cake cut evenly

Which numbers have the third power 8? You know 2. But a third of a full turn is 120°, and if you turn three times by 120°, you are back at the start. So 2(cos 120° + i sin 120°) works, too, and also the one with 240°.

!geo O=0,0 A=2,0 B=-1,1.732 C=-1,-1.732 (O:2 OA OB OC [ABC] | The three cube roots of 8 divide the circle into three equal parts.

As a + bi, they are 2, −1 + √3i, and −1 − √3i. In the same way there are four fourth roots, five fifth roots, and so on. They always lie on a circle, like the slices of a cake. A real number seems to have only one or two roots because the others are not on the number line.

## Distance on the map

The distance between z and w is \|z − w\|. For 2 + i and 6 + 4i: the difference is 4 + 3i, and its length is 5. This is the distance formula that you already know, in a shorter form.

## Who needs this?

Every phone, every loudspeaker, and every power plant. An alternating current has a strength and a phase, so a length and an angle. If an engineer adds a coil to a circuit, the current is multiplied by a complex number: it becomes weaker and is turned a little. Two multiplications and one addition instead of a page full of sine formulas. This is why the "imaginary" numbers keep the lights on in your room.
