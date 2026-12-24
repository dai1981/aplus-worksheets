## No right angle? No problem

SOH CAH TOA only works with a right angle. But a lot of triangles don't have one: three islands in Georgian Bay, a slanted roof, a soccer player between two goalposts. For those there are two laws.

!geo A=0,0 B=9,0 C=3.2,5.4 AB:c BC:a CA:b <CAB:A <ABC:B <BCA:C | Side a lies across from angle A, b across from B, c across from C.

## The sine law

{a//sin A} = {b//sin B} = {c//sin C}

**Why it's true:** drop a height h from C. In the left triangle h = b sin A. In the right one h = a sin B. It's the *same* h! So b sin A = a sin B. Divide by both sines, done.

You need one complete *pair* (side and opposite angle).

::: Find a side
? A = 44°, B = 52°, a = 15 cm
b = {15 × sin 52°//sin 44°}
15 × 0.7880 ÷ 0.6947
= about 17.0 cm
:::

Bigger angle, bigger side: 52° > 44° and 17 > 15. Always check that.

::: Find an angle
? A = 49°, a = 17, b = 12
sin B = {12 × sin 49°//17}, about 0.5327
= B is about 32.2°
:::

For angles, turn the law upside down: sines on top.

## The cosine law

c^(2) = a^(2) + b^(2) − 2ab cos C

It looks like Pythagoras with a correction. If C = 90°, then cos C = 0 and the correction is gone.

**Where it comes from:** drop the height from A onto BC. It cuts off a piece of length b cos C, and the height is b sin C. What's left of a is a − b cos C. Pythagoras: c² = (b sin C)² + (a − b cos C)². Expand, use sin²C + cos²C = 1, and there it is.

::: Two sides and the angle between
? a = 8 km, b = 11 km, C = 65°
64 + 121 − 2 × 8 × 11 × cos 65°
185 − 176 × 0.4226 ≈ 110.6
= c is about 10.5 km
:::

**The famous mistake:** 185 − 176 = 9, and then times cos 65°. No! Multiply first, then subtract.

::: Three sides, looking for an angle
? a = 7, b = 9, c = 10. How big is C?
cos C = {49 + 81 − 100//2 × 7 × 9} = {30/126}
= C is about 76.2°
:::

## Which one?

| You know | Use |
| a right angle | SOH CAH TOA |
| a side with its opposite angle, and something else | sine law |
| two sides and the angle *between* | cosine law |
| all three sides | cosine law |

Only two angles? Then you've got the third as well. After that, use the sine law. And after one step with the cosine law, the sine law is usually faster.

## The area for free

Area = {1/2}ab sin C. For the 8 km and 11 km above: 0.5 × 88 × 0.9063, about 39.9 km². No height needed.

## Lost in Algonquin

::: By canoe
? From camp you paddle 3 km to an island, turn, and paddle 4 km to a beach. The angle at the island is 72°. How far is it straight back to camp?
9 + 16 − 24 × cos 72° ≈ 25 − 7.4 = 17.6
= about 4.2 km
:::

Try it on the schoolyard: three bottles as corners, measure all three sides with a tape, *calculate* the angles, then measure them with a big protractor or a compass app. Do yours add up to 180°? How many degrees are you off? Surveyors have measured all of Canada in triangles that way, long before satellites.

## For grown-ups in Ontario

In MPM2D the two laws are used for *acute* triangles; obtuse ones and the "ambiguous case" follow in Grade 11 (MCR3U). Some of the practice questions on this page already have obtuse angles. The rules are the same. Only watch out with sin^(−1): it always gives the acute angle. If a triangle obviously has an obtuse one, find the smaller angles first.
