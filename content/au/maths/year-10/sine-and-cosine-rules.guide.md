## When there's no right angle

SOH CAH TOA only works in right-angled triangles. But most triangles aren't right-angled: a block of land, a sail, the path between three buoys. The trick is always the same: draw a **height**. It cuts the triangle into two right-angled ones. If you do this once with letters, you get three rules that you can use directly.

In all of them, side a is *opposite* angle A, b opposite B and c opposite C.

!geo A=0,0 B=9,0 C=3,4.6 -F=3,0 [ABC] AB:c BC:a CA:b ~CF:h <CFB: | The height h from C

## 1. The area

In the left triangle, sin A = {h//b}, so h = b sin A. Put that into {1/2} × base × height:

**Area = {1/2}bc sin A**: two sides and the angle *between* them.

::: A block of land
? Two sides of a block measure 38 m and 45 m, and the angle between them is 74°. How large is it?
{1/2} × 38 × 45 × sin 74° = 821.8…
= about 822 m^2
:::

## 2. The sine rule

You can read the height off on the left, h = b sin A, and on the right, h = a sin B. It's the same h! So b sin A = a sin B, and that means

**{a//sin A} = {b//sin B} = {c//sin C}**

A side and its opposite angle belong together. If you know one whole **pair**, you can use the sine rule.

::: Across the river
? From A and B, 60 m apart on the bank, you look at a tree C on the other side. ∠A = 48°, ∠B = 71°. How far is the tree from B?
∠C = 180 − 48 − 71 = 61° (opposite the 60 m)
{BC//sin 48°} = {60//sin 61°}
BC = 60 × sin 48° ÷ sin 61° = 50.98…
= about 51 m
:::

## 3. The cosine rule

What if you know two sides and the angle between them? Then there's no complete pair. Look at the picture: the left piece of the base is b cos A, so the right piece is c − b cos A. Pythagoras in the right triangle:

a^2 = h^2 + (c − b cos A)^2 = b^2 sin^2 A + c^2 − 2bc cos A + b^2 cos^2 A

And because sin^2 A + cos^2 A = 1, the two b^2-terms become one:

**a^2 = b^2 + c^2 − 2bc cos A**

It's Pythagoras with a correction. If A = 90°, then cos A = 0, and the correction disappears.

::: The fence
? How long is the third side of the block of land above?
38^2 + 45^2 − 2 × 38 × 45 × cos 74°
1444 + 2025 − 942.6… = 2526.3…
√2526.3
= about 50.3 m
:::

Don't work out (b^2 + c^2 − 2bc) first and then multiply by the cosine! The multiplication 2bc cos A comes *before* the subtraction. And don't forget the root at the end.

For an **angle**, rearrange it:

**cos A = {b^2 + c^2 − a^2//2bc}**

::: Three sides
? A triangle has sides of 6, 8 and 11 cm. How big is its largest angle?
It's opposite the longest side.
{36 + 64 − 121//96} = −0.21875
cos^(−1)(−0.21875) = 102.6…
= about 102.6°
:::

The cosine is negative, so the angle's **obtuse**. That's practical: the cosine tells you by itself.

## Which rule?

| You know … | Take … |
| two angles and a side | sine rule |
| a side and its angle, and another side | sine rule |
| two sides and the angle between them | cosine rule |
| three sides | cosine rule |
| a right angle | SOH CAH TOA |

In short: a complete pair → sine rule. No pair → cosine rule.

Once you've got one pair with the cosine rule, you can go on with the sine rule. Look for the *smaller* angle first, because that can't be obtuse.

## The sine rule's trap

sin 53° = 0.7986… and sin 127° = 0.7986… The same! sin(180° − θ) = sin θ. Your calculator only ever gives you the acute angle. But the obtuse one could be right as well.

::: Two triangles
? a = 5, b = 7 and ∠A = 35°. Find ∠B.
sin B = 7 × sin 35° ÷ 5 = 0.803…
B = 53.4° or B = 180 − 53.4 = 126.6°
Is there room for the second one? 126.6 + 35 = 161.6, less than 180. Yes!
= Both are possible.
:::

Draw it: a side of 7 cm, an angle of 35°, and then swing a 5 cm side with your compass. It cuts the base line *twice*. But if a is longer than b, there's only one triangle.

## At sea

::: Two ships
? Two ships leave port. One sails 12 km on a bearing of 030°, the other 9 km on a bearing of 140°. How far apart are they?
Angle between them: 140 − 30 = 110°
144 + 81 − 2 × 12 × 9 × cos 110° = 298.8…
= about 17.3 km
:::

Subtract the bearings, and you've got the angle between the two paths. With an obtuse angle the cosine is negative, so −2bc cos A becomes *plus*, and the distance is longer than with 90° (15 km). That fits.

## Measure your school oval

Choose three trees or posts. Measure the three sides by pacing (or with a tape), and calculate all the angles with the cosine rule. Then measure one of the angles with a phone compass: stand at one post and take the bearings of the other two. How far off are you? In the same way you can find the area of any plot, however crooked it is: split it into triangles.

## For parents and carers

If you've got a plan of your block of land, look at it together. The surveyor has written a length and a bearing on every side. From these your child can calculate the area, and compare it with what's in the contract. It takes a while, but it's exactly what a surveyor does.
