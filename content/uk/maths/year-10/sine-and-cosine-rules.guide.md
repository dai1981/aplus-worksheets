## No right angle any more

SOH CAH TOA needs a right angle. Most triangles don’t have one. For them there are two rules. Both come from drawing a height and using what you know already.

**Label first:** angles A, B, C in capital letters. The side *opposite* each has the small letter.

!draw 430 180 ; p H+G 40,150 300,150 200,30 ; ~ 200,30 200,150 R 2 ; t 26 166 "A" 18 ; t 314 166 "B" 18 ; t 200 20 "C" 18 ; t 106 82 "b" 18 O ; t 264 82 "a" 18 O ; t 130 172 "c" 18 O ; t 212 102 "h" 16 R | The height h belongs to two right-angled triangles at once.

## Where the sine rule comes from

In the left triangle h = b sin A. In the right one h = a sin B. It’s the same h! So b sin A = a sin B, and therefore

**{a//sin A} = {b//sin B}** (and the same for c)

In plain words: the longer the side, the larger the angle opposite it.

::: Find a side
? A = 47°, B = 71°, a = 9 cm. Find b.
{b//sin 71°} = {9//sin 47°}
b = 9 × sin 71° ÷ sin 47°
= 11.6 cm
:::

::: Find an angle
? a = 8, b = 6, A = 74°. Find B.
sin B = {6 × sin 74°//8} = 0.721
= 46.1°
:::

For an angle turn everything upside down: sin on top. Then the unknown is already in the right place.

## Where the cosine rule comes from

It’s **Pythagoras with a correction**.

**a² = b² + c² − 2bc cos A**

- A = 90°: cos A = 0, the last part disappears, and plain Pythagoras is left.
- A less than 90°: something is taken away. The side is shorter.
- A more than 90°: cos is *negative*, and minus minus makes plus. The side is longer.

Open and close a pair of scissors, and you can feel it.

::: Find a side
? b = 7, c = 10, A = 38°. Find a.
a² = 49 + 100 − 2 × 7 × 10 × cos 38°
a² = 149 − 110.32 = 38.68
= 6.2
:::

**Don’t** calculate 149 − 140 first, and then × cos 38°. The 140 belongs to the cos. Type in the whole line at once.

::: Find an angle
? The sides are 5, 6 and 9. What’s the largest angle?
It is opposite the 9.
cos A = {5² + 6² − 9²//2 × 5 × 6} = {−20//60}
= 109.5°
:::

A negative cos: an obtuse angle. The calculator tells you by itself.

## Which rule?

| You know | Take |
| a side and the angle opposite it, and one more thing | sine rule |
| two sides and the angle *between* them | cosine rule |
| all three sides | cosine rule |
| two angles and any side | sine rule (find the third angle first, if you need it) |

If there is a complete **pair** (side and opposite angle), use sine. If not, use cosine.

## Area = {1/2}ab sin C

{1/2} × base × height. The height is a sin C. So it’s nothing new.

::: A triangular field
? Two sides of 120 m and 85 m meet at an angle of 62°. How large is the field in hectares?
{1/2} × 120 × 85 × sin 62° = 4,503 m²
= About 0.45 ha
:::

::: Backwards
? A triangle with sides of 10 cm and 12 cm has an area of 30 cm². What could the angle between them be?
60 × sin C = 30, so sin C = 0.5
= 30° **or** 150°
:::

## The second answer

sin 150° is the same as sin 30°. In general sin(180° − x) = sin x. When you look for an *angle* with sin, there may be two. The calculator gives you only the acute one.

::: Obtuse
? a = 7, b = 11, A = 35°. B is obtuse. How big is it?
sin B = {11 × sin 35°//7} = 0.901
Calculator: 64.3°. The other one: 180 − 64.3
= 115.7°
:::

The larger angle has to be opposite the larger side. If that’s not true, take the other one. With cos you never have this problem.

## Both rules, one after the other

::: A plot of land
? AB = 60 m, AD = 45 m, angle A = 80°, angle BDC = 50°, angle C = 65°. How long is BC?
Triangle ABD: BD² = 3,600 + 2,025 − 5,400 × cos 80° = 4,687
BD = 68.5
Triangle BDC: {BC//sin 50°} = {68.5//sin 65°}
= 57.9 m
:::

Keep BD in the calculator’s memory, and don’t round.

## Triangles all over the country

From 1784 on, General William Roy measured a line on Hounslow Heath near London, about 5 miles long, first with wooden rods, then with rods of glass. It was exact to within a few inches. From its two ends his men measured angles to a church tower. With the sine rule they had two new sides, and from those new triangles, until the whole of Britain was covered. That was the beginning of the **Ordnance Survey**. On many hills you’ll still find the white concrete pillars. They’re called *trig points*, and now you know why.
