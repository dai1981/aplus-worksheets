## When there is no right angle

SOH CAH TOA needs a right angle. Most triangles have none. But you can always cut a triangle into two right ones by drawing an altitude, and that is exactly how both laws are proved. Somebody did the work once, and since then we only use the result.

!geo A=0,0 B=9,0 C=3,4.5 -D=3,0 [ABC] AB:c BC:a AC:b ~CD:h <CDB | h = b sin A, and also h = a sin B. So b sin A = a sin B: this is the Law of Sines.

The naming rule is strict: side a lies **opposite** angle A. A side has a small letter, and the angle across from it has the same capital letter.

## Which law do I need?

Look for a complete pair: a side **and** its opposite angle, both known.

| You know | A complete pair? | Use |
| two angles and any side | yes, after finding the third angle | Law of Sines |
| two sides and the angle opposite one of them | yes | Law of Sines (two answers possible) |
| two sides and the angle **between** them | no | Law of Cosines |
| three sides | no | Law of Cosines |

If there is a pair, take sines. If there is none, take cosines. That is all.

## The Law of Sines in practice

::: Find the third angle first
? ∠A = 52°, ∠C = 71°, a = 14. Find b.
b belongs to ∠B, and ∠B = 180 − 52 − 71 = 57.
{b//sin 57°} = {14//sin 52°}.
b = 14 × sin 57° ÷ sin 52°.
= about 14.9
:::

Check: ∠B is a little larger than ∠A, so b must be a little longer than a. It is.

For an unknown **angle**, turn the fractions around, so that the unknown is on top.

::: Find an angle
? ∠A = 64°, a = 15, b = 11. Find ∠B.
{sin B//11} = {sin 64°//15}.
sin B = 11 × sin 64° ÷ 15 = 0.6591.
= about 41.2°
:::

## The case with two answers

The sine has a weakness: sin 41° and sin 139° are the same number. So when you look for an angle with sin^(−1), the calculator always shows the acute one, and the obtuse one may be possible as well.

::: Try the second angle
? ∠A = 35°, a = 8, b = 12. Find ∠B.
sin B = 12 × sin 35° ÷ 8 = 0.8604.
Calculator: B = 59.4°. Second try: 180 − 59.4 = 120.6°.
Does it fit? 35 + 120.6 = 155.6, less than 180. So yes.
= 59.4° or 120.6°
:::

In the example before this one, the second try would be 138.8°. But 64 + 138.8 is more than 180, so there is only one answer. The short test: if the side opposite the **known** angle is the longer one of the two, there is only one triangle.

## The Law of Cosines is Pythagoras with a correction

c^2 = a^2 + b^2 − 2ab cos C

If C is 90°, then cos C = 0, and the last part disappears. What is left is the Pythagorean theorem. If C is smaller, something is taken away, and c gets shorter. If C is obtuse, the cosine is negative, minus times minus is plus, and c gets longer. Think of a door that opens.

::: Two sides and the angle between
? a = 7, b = 10, ∠C = 120°. Find c.
c^2 = 49 + 100 − 2 × 7 × 10 × cos 120°.
cos 120° = −0.5, so c^2 = 149 + 70 = 219.
= about 14.8
:::

Warning for the calculator: 149 − 140 × cos 120° is **not** 9 × cos 120°. Multiplication comes first. Type the whole line at once, and take the root at the end.

::: Three sides
? a = 5, b = 8, c = 9. Find the largest angle.
The largest angle is opposite 9, so it is C.
81 = 25 + 64 − 80 cos C. <!--wrong-->
−8 = −80 cos C, so cos C = 0.1.
= about 84.3°
:::

If you need all three angles, find the **largest** one with cosines first. The other two are then acute for sure, and the Law of Sines cannot trick you any more.

## Area without a height

Area = {1/2}ab sin C. Two sides and the angle between them are enough. The part b sin C is simply the height, hidden in the formula.

For a = 9, b = 12, and C = 40°, the area is 0.5 × 108 × sin 40° = 34.7. With C = 140° it is the same area! The two triangles have different shapes, but equal heights.

## Across a lake

You want to know the distance between two ends of a lake, A and B. You cannot walk through the water. So you go to a point C on the shore from which you see both. You measure CA = 210 m, CB = 180 m, and the angle at C, 75°. Then AB^2 = 210^2 + 180^2 − 2 × 210 × 180 × cos 75° = 76,500 − 19,567 = 56,933, and AB is about 239 m. Surveyors work like this every day, and so do pilots, who correct their course for the wind with the same triangle.
