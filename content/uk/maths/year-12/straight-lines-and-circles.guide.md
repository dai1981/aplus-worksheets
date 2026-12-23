## The line you should prefer

y = mx + c is fine at GCSE. At A level use

**y − y₁ = m(x − x₁)**

You put in one point and the gradient, and you’re finished. No looking for c. It’s nothing but the definition of the gradient, {y − y₁//x − x₁} = m, multiplied out.

::: In the wanted form
? The line through (4, −1), perpendicular to 3x − 2y = 5. Give it as ax + by + c = 0 with integers.
3x − 2y = 5 has the gradient {3/2}. So m = −{2/3}.
y + 1 = −{2/3}(x − 4)
3y + 3 = −2x + 8
= 2x + 3y − 5 = 0
:::

They really want integers, and 0 on the right. Otherwise it costs a mark.

## A circle anywhere

All points at the distance r from (a, b). Pythagoras: **(x − a)² + (y − b)² = r²**.

(x − 2)² + (y + 5)² = 49: centre (2, −5), radius 7. Signs turned round, and *the root*.

::: It’s hidden
? Find the centre and radius of x² + y² − 10x + 6y + 9 = 0.
(x − 5)² − 25 + (y + 3)² − 9 + 9 = 0
(x − 5)² + (y + 3)² = 25
= (5, −3), radius 5
:::

Complete the square twice. Every −25 and −9 goes over to the other side as a plus.

If you get r² = 0, it’s a single point. If it’s negative, there’s no circle at all. So "for which k is this a circle?" means r² > 0.

## Use the geometry

Three circle facts you’ve known since GCSE do most of the work here:

1. The tangent is perpendicular to the radius.
2. The perpendicular bisector of a chord goes through the centre.
3. The angle in a semicircle is 90°.

::: Tangent
? Find the tangent to (x − 3)² + (y − 1)² = 20 at (7, 3).
Radius: from (3, 1) to (7, 3): {2/4} = {1/2}
Tangent: −2
= y − 3 = −2(x − 7), or y = −2x + 17
:::

::: Through three points
? Find the circle through A (1, 7), B (7, 5) and C (−1, 1).
Look first: AB has the gradient −{1/3}, AC {−6//−2} = 3. The product is −1: a right angle at A!
So BC is a *diameter*. Centre: (3, 3). r² = 16 + 4 = 20.
= (x − 3)² + (y − 3)² = 20
:::

Without the right angle you’d draw two perpendicular bisectors and let them cross. It’s worth looking for two minutes *before* you calculate for ten.

## A line and a circle

Substitute, and look at the discriminant. Or do it geometrically: is the distance from the centre to the line smaller than r?

::: Touching
? For which c is y = 2x + c a tangent to x² + y² = 45?
x² + (2x + c)² = 45
5x² + 4cx + c² − 45 = 0
16c² − 20(c² − 45) = 0, so c² = 225
= c = 15 or c = −15
:::

::: How long is the tangent?
? From P (9, 8) a tangent is drawn to (x − 1)² + (y − 2)² = 36. How far is it to the point of contact?
From P to the centre: √(64 + 36) = 10
A right angle at the point of contact: √(100 − 36)
= 8
:::

You didn’t need to know *where* it touches.

## Two circles

Compare the distance d between the centres with the radii.

| d | The circles … |
| more than r + R | lie apart |
| = r + R | touch from outside |
| between R − r and r + R | cut twice |
| = R − r | touch from inside |

::: What about these?
? x² + y² = 16 and (x − 6)² + (y − 8)² = 36
d = √(36 + 64) = 10, and 4 + 6 = 10
= They touch from outside
:::

::: The common chord
? Where do x² + y² = 25 and (x − 7)² + y² = 32 meet?
Subtract one equation from the other: x² − (x − 7)² = −7
14x − 49 = −7, so x = 3
= (3, 4) and (3, −4)
:::

If you subtract two circle equations, the squares vanish, and what’s left is a *straight line*. It goes through both points.

## The nearest and the furthest

::: From outside
? Which point of (x − 4)² + (y − 3)² = 4 is furthest from the origin, and how far is it?
The centre is 5 away. The way goes through it and out on the other side: 5 + 2.
= 7 (and the nearest is 3 away)
:::

No calculus. Just a line through the centre.

## An earthquake, three circles

A seismograph can tell how *far* away an earthquake was, because the two kinds of waves travel at different speeds. The further, the longer the gap between them. One station: a circle. Two stations: two points. Three stations, and you know the place. So whenever you hear on the news "The epicentre was 30 km south of …", somebody has just solved this chapter.
