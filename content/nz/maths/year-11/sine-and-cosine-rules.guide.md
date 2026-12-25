## Cook Strait has no right angles

A swimmer sets off for the South Island. From one lighthouse you can measure an angle, from another one the distance. But the triangle is crooked, and SOH CAH TOA is only for right angles. Now what?

You make right angles yourself. Drop a height into the triangle, and there are two of them. Both of the new rules come from this one line.

## Where the sine rule comes from

!geo A=0,0 B=9,0 C=3,5 -H=3,0 AB BC AC CH~ ~CH <CHB CH:h AC:b BC:a | The height h belongs to both small triangles

On the left: h = b × sin A. On the right: h = a × sin B. It's the same h! So b sin A = a sin B, or

**{a//sin A} = {b//sin B} = {c//sin C}**

And because the area is {1/2} × base × height, you get at the same time: **area = {1/2} × b × c × sin A**. Two sides and the angle between them.

## Where the cosine rule comes from

The same picture. The foot of the height is x = b cos A away from A, and c − x from B. Twice Pythagoras: b² = h² + x² and a² = h² + (c − x)². Subtract: a² − b² = c² − 2cx. Put x in:

**a² = b² + c² − 2bc cos A**

Pythagoras with a correction. At 90° the cosine is 0, and the correction disappears. Below 90° a gets shorter, above it longer. Now you know why there's a minus there.

## Which one?

| You have | Take |
| a side **and its opposite** angle, plus something | sine rule |
| two sides and the angle between | cosine rule |
| three sides | cosine rule, looking for the angle |

::: Two sides and the angle between
? Two tracks leave a hut at an angle of 65°. One group has walked 7 km, the other 5 km. How far apart?
a² = 49 + 25 − 70 × cos 65°
a² = 74 − 29.58 = 44.42
= 6.7 km
:::

Careful with the order: 74 − 70 × cos 65°, and **not** 4 × cos 65°. Times comes before minus.

::: Three sides
? 6, 8, 11: the largest angle is opposite 11.
cos C = (36 + 64 − 121) ÷ (2 × 6 × 8) = −0.21875
= 102.6°
:::

The minus isn't a mistake. It says: more than 90°.

## The trap in the sine rule

sin 30° = 0.5, but sin 150° = 0.5 as well. Your calculator only ever tells you the small one. If you know two sides and an angle that *isn't* between them, there may be **two** triangles.

A = 40°, a = 7, b = 10: sin B = 10 × sin 40° ÷ 7 = 0.918. B = 66.7° or 113.3°. Both of them fit (40 + 113.3 < 180). In an answer give both, or say with a reason why one of them can't be.

Tip: look for the *largest* angle first with the cosine rule. Then the other two are certainly below 90°, and there's no trap.

## A section with no right angle

A quadrilateral section: 28 m, 35 m, 31 m, 24 m, with one diagonal of 40 m. Two triangles. For each of them the angle with the cosine rule, then {1/2}bc sin A.

First one (28, 35, 40): cos = (784 + 1225 − 1600) ÷ 1960 = 0.2087. Angle 78.0°. Area {1/2} × 28 × 35 × sin 78.0° = 479 m². The second one in the same way: 372 m². Together **851 m²**. Every land title in the country has been worked out like that at some time.

## New Zealand, measured by triangles

In the 19th century surveyors measured *one* line very exactly and after that only angles, from hilltop to hilltop. With the sine rule, all the other sides followed. The white pyramids of wood and metal on many hills, the **trig stations**, are what's left of it. "Trig" comes from trigonometry.

## Try these

1. a = 9, A = 50°, B = 72°. b?
2. Area with sides 6 and 11 and 40° between them
3. Sides 5 and 9 with 120° between them. The third side?
4. Triangle 7, 7, 10. The angle opposite 10?

*Answers: 11.2. 21.2. √151 = 12.3. 91.2°.*

## For families

Look for the trig station on your nearest hill (it's marked with a triangle on the topographic map), and walk up. From there you can see others. That's what they were built for. Sandwiches at the top taste better if you know that the shape of the whole country hangs on that point.
