## Up on the big wheel

A big wheel at a funfair has a radius of 20 m, and its centre is 22 m above the ground. One turn takes 8 minutes. You get on at the bottom. How high are you after t minutes?

In 8 minutes you go through 360°, so 45° each minute. Below the centre you are 20 cos(45t) lower than 22 m:

h = 22 − 20 cos(45t)

!fn 0 8 0 45 1 5 22-20*cos(pi*x/4) ~0*x+32 | Height in metres against time in minutes. Dashed: 32 m

From 32 m up you can see over the trees to the sea. **When** is that?

::: Two moments, not one
? Solve 22 − 20 cos(45t) = 32 for 0 ≤ t ≤ 8.
cos(45t) = −{1/2}
Cosine is negative in the second and third quadrants: 120° and 240°
t = 120 ÷ 45 or 240 ÷ 45
= About 2 min 40 s and 5 min 20 s
:::

Your calculator only gives 120°. The other one is up to you. So you can see the sea for 2 minutes and 40 seconds.

## Finding every solution

Think of the unit circle: cos is how far across, sin is how far up.

| If the reference angle is A | the four places are |
| 1st quadrant | A |
| 2nd | 180° − A |
| 3rd | 180° + A |
| 4th | 360° − A |

Sine is positive in the 1st and 2nd, cosine in the 1st and 4th, tan in the 1st and 3rd.

::: Three times as many
? Solve sin 3x = {1/2} for 0° ≤ x ≤ 360°.
If x goes to 360°, then 3x goes to 1080°. That is three turns.
3x = 30, 150, then add 360: 390, 510, and again: 750, 870
Only now divide by 3.
= x = 10°, 50°, 130°, 170°, 250°, 290°
:::

If you divide by 3 first and add 360° afterwards, four of the six are lost.

## Pythagoras in disguise

A point on the unit circle is (cos A, sin A) and is 1 from the centre. So cos^2 A + sin^2 A = 1. That is just the theorem of Pythagoras.

::: Use it to swap
? Solve 2 sin^2 x + 3 cos x = 0 for 0° ≤ x ≤ 360°.
Write sin^2 x as 1 − cos^2 x: 2 − 2cos^2 x + 3 cos x = 0
2cos^2 x − 3 cos x − 2 = 0, so (2 cos x + 1)(cos x − 2) = 0
cos x = 2 is impossible.
= cos x = −{1/2}, so x = 120° or 240°
:::

Never divide both sides by cos x or sin x. You would throw away every solution where it is 0. Factorise instead.

## The cosine rule, in four lines

You may be asked to prove it at Higher Level. Put C at the origin and CB along the x-axis. Then B is (a, 0) and A is (b cos C, b sin C). The distance formula gives:

c^2 = (b cos C − a)^2 + (b sin C)^2
= b^2(cos^2 C + sin^2 C) + a^2 − 2ab cos C
= a^2 + b^2 − 2ab cos C

The same picture, with two points on the unit circle, gives cos(A − B) = cos A cos B + sin A sin B. From this one formula most of the others in the booklet follow.

::: An exact value
? Find cos 15° in surd form.
cos(45° − 30°) = cos 45° cos 30° + sin 45° sin 30°
{√2//2} × {√3//2} + {√2//2} × {1/2}
= {√6 + √2//4}
:::

## When one triangle becomes two

Two sides and an angle that is **not** between them can fit two different triangles. With a = 7, b = 10 and A = 40° the sine rule gives sin B about 0.918. So B is 66.7° or 113.3°. Both leave room for a third angle, so both are possible. The question usually has a word that decides, such as “obtuse”.

## Radians, where they belong

Arc length rθ and sector area {1/2}r^2θ work only in radians. So do the derivatives of sin and cos. If a question contains π, switch the calculator, and switch it **back** afterwards.

## Check yourself

1. Solve tan x = −1 for 0° ≤ x ≤ 360°.
2. How high are you on the wheel after 5 minutes?
3. Find sin 75° in surd form.

*Answers: 1. 135° and 315°. 2. 22 − 20 cos 225°, about 36.1 m. 3. The same as cos 15°.*
