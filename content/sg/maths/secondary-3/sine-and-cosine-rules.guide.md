## Beyond the right angle

Three walkers stand at Marina Barrage, at the Merlion and at the Flyer. The triangle between them has no right angle. SOH CAH TOA is of no use here, unless you build a right angle yourself. This is exactly how the two new rules arise.

## Obtuse angles

On a circle of radius 1, sin θ is the height of the point and cos θ its x-value. For an obtuse angle the point has moved to the left: the height is the same as for 180° − θ, but x is negative.

sin(180° − θ) = sin θ and cos(180° − θ) = −cos θ

So sin 150° = sin 30° = 0.5, and cos 120° = −cos 60° = −0.5.

**Watch out:** sin θ = 0.5 has two answers in a triangle, 30° **and** 150°. The calculator shows only the first. For the cosine there is no doubt: negative means obtuse.

## Area = ½ab sin C

::: Proof
? Draw the height h from B on AC (side b). In the right-angled part: h = a sin C.
Area = {1/2} × b × h
= {1/2}ab sin C
:::

C is the angle **between** a and b.

## The sine rule

Write the same area three times: {1/2}ab sin C = {1/2}bc sin A = {1/2}ca sin B. Divide everything by {1/2}abc:

{sin A//a} = {sin B//b} = {sin C//c}

That is the proof! You need a **pair**: a side and its opposite angle.

::: Side
? ∠A = 48°, ∠B = 75°, a = 10 cm. Find b.
{b//sin 75°} = {10//sin 48°}
b = {10 sin 75°//sin 48°}
= 13.0 cm (3 s.f.)
:::

::: Two possible angles
? ∠A = 35°, a = 7 cm, b = 10 cm. Find ∠B.
sin B = {10 sin 35°//7} = 0.8194
B = 55.0° or 180° − 55.0° = 125.0°
Both fit: 35 + 125 = 160 is less than 180.
= 55.0° or 125.0°
:::

This is the "SSA" problem from congruence, in numbers. If b were shorter than a, only the acute angle would be possible, because the greater angle lies opposite the greater side.

## The cosine rule

::: Proof with Pythagoras
? Let D be the foot of the height from C on AB, and AD = x. Find a.
h^2 = b^2 − x^2 (left triangle)
a^2 = h^2 + (c − x)^2 = b^2 − x^2 + c^2 − 2cx + x^2
x = b cos A
= a^2 = b^2 + c^2 − 2bc cos A
:::

It is Pythagoras with a correction. For A = 90° the correction is 0. For an obtuse angle cos A is negative, so a becomes longer.

::: Third side
? b = 8 cm, c = 11 cm, ∠A = 57°
a^2 = 64 + 121 − 176 cos 57° = 89.14…
= 9.44 cm (3 s.f.)
:::

::: Angle from three sides
? Sides 5, 7 and 10 cm. Find the greatest angle.
It lies opposite 10: cos θ = {25 + 49 − 100//70} = −{26/70}
= 111.8° (1 d.p.)
:::

Typing hint: b^2 + c^2 − 2bc cos A is not (b^2 + c^2 − 2bc) cos A. Type it in one go and let the calculator care for the order.

## Which rule?

| You know | Use |
| a side with its opposite angle, and one more | sine rule |
| two sides and the included angle | cosine rule |
| three sides | cosine rule |
| two sides and the included angle, area wanted | {1/2}ab sin C |

After the cosine rule, continue with the sine rule, but find the **smaller** of the two remaining angles first. It cannot be obtuse, so no doubt arises.

## A shortest distance

::: Path through a park
? In △PQR, PQ = 300 m, PR = 420 m and ∠QPR = 68°. How far is P from the path QR?
QR^2 = 300^2 + 420^2 − 2 × 300 × 420 cos 68°, QR = 414.7… m
Area = {1/2} × 300 × 420 sin 68° = 58 413 m²
58 413 = {1/2} × 414.7 × h
= 282 m (3 s.f.)
:::

The shortest distance is always the perpendicular one. Area forwards, area backwards: this trick appears almost every year.

## Common mistakes

1. Calculator in radian mode
2. Sine rule with a side and an angle that are not opposite each other
3. The second possible angle forgotten

## Check yourself

1. Find the area for a = 9, b = 12, C = 150°.
2. A triangle has sides 6, 6 and 10. Find its greatest angle.
3. ∠A = 40°, ∠C = 65°, b = 20. Find a.
4. cos A = −0.6. Find sin A without a calculator.

*(1: 27. 2: 112.9°. 3: ∠B = 75°, a = 13.3. 4: 0.8)*
