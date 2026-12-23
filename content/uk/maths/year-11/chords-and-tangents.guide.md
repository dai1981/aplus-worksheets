## Why does the middle of the circle know so much?

A circle is the most symmetrical shape there is. Fold it along any diameter: the two halves fit. All the facts in this unit come from that.

Fold a circle so that the end A of a chord lies exactly on the other end B. The crease goes through the centre. It cuts the chord in half, and it’s perpendicular to it. Three facts for one fold.

!draw 430 200 ; o 110 100 85 H+G ; - 42,151 178,151 O 3 ; ~ 110,100 110,151 R 2.5 ; - 110,100 178,151 G 3 ; o 110 100 4 K ; - 110,141 120,141 K 1.5 ; - 120,141 120,151 K 1.5 ; t 100 92 "O" 16 ; t 28 162 "A" 16 ; t 192 162 "B" 16 ; t 152 118 "r" 17 G ; t 98 128 "d" 17 R ; t 145 168 "half" 13 O ; t 315 80 "r² = d² + (half chord)²" 16 ; t 315 110 "the radius is always" 14 ; t 315 130 "the longest side" 14 | Every chord question is this triangle.

::: The proof
? Prove that the perpendicular from O to a chord AB cuts it in half.
Call the foot M. OA = OB (radii). OM belongs to both. Two right angles.
So triangles OMA and OMB are congruent (RHS).
= MA = MB ∎
:::

## The magic triangle

One triangle, and you know two of three things: r, d (the distance from the centre), and *half* the chord.

::: Find the radius
? A chord of 24 cm is 5 cm from the centre. How big is the circle?
Half: 12. r² = 144 + 25 = 169
= 13 cm
:::

::: Find the chord
? r = 17, d = 8. How long is the chord?
Half: √(289 − 64) = 15
= 30
:::

Two places where marks disappear: *halving* at the beginning, and *doubling* at the end.

::: Two parallel chords
? In a circle of radius 10 cm there are two parallel chords of 12 cm and 16 cm. How far apart are they?
Distances from the centre: 8 cm and 6 cm.
On different sides: 14 cm. On the same side: 2 cm.
= There are two answers
:::

Did you think of both? "Draw it" doesn’t always help here, because you’ll draw just one of them.

## Archaeologists do this

You’ve dug up a piece of an old plate. How big was the whole one? Lay a ruler across: a chord of 18 cm. Measure from the middle of the chord out to the edge: 3 cm.

::: The broken plate
? Find the radius.
The distance from the centre is r − 3.
r² = 9² + (r − 3)²
r² = 81 + r² − 6r + 9, so 6r = 90
= 15 cm
:::

The r² vanishes. Builders use the same trick for an arch over a door.

## Tangents

A tangent touches the circle at **one** point, and there it makes an angle of 90° with the radius.

Why? Every other point of the tangent lies outside the circle, so it is further from O. The radius is the *shortest* way from O to the line. And the shortest way to a line is always the perpendicular.

::: How far can you see?
? You’re on a beach. Your eyes are 1.6 m above the water. The Earth’s radius is about 6,370 km. How far away is the horizon?
Your line of sight is a tangent. d² = (6370 + 0.0016)² − 6370²
= 2 × 6,370 × 0.0016 (nearly), about 20.4
= About 4.5 km
:::

From a lighthouse 50 m high: √(2 × 6,370 × 0.05), about 25 km. That’s why sailors climbed up the mast.

## Two tangents: an ice-cream cone

From a point T outside you can draw exactly two tangents. TA and TB are **equal**. TO divides the angle between them into halves.

::: The proof
? Prove that TA = TB.
OA = OB (radii). OT is in both triangles. The angles at A and B are 90°.
= Congruent (RHS), so TA = TB ∎
:::

::: Angles
? Angle ATB is 64°. Find angles AOB and OAB.
The four angles of OATB make 360°: 360 − 90 − 90 − 64 = 116
Triangle OAB is isosceles: (180 − 116) ÷ 2
= 116° and 32°
:::

::: A triangle around a circle
? A circle fits exactly inside a triangle. The three sides touch it. From one corner the tangents are 5 cm long, from the second 7 cm, and from the third 4 cm. What is the perimeter?
Each length appears *twice*.
2 × (5 + 7 + 4)
= 32 cm
:::

## A belt round two wheels

A bicycle chain leaves each chain wheel along a tangent. How long is the straight piece? Say the centres are 41 cm apart, and the radii are 12 cm and 3 cm. Push the small circle’s radius away from the large one: what’s left is a right-angled triangle with 41 as the hypotenuse and 12 − 3 = 9. √(41² − 9²) = √1,600 = **40 cm**. Try to draw it, and find the triangle!

## Three steps for each question

1. Mark the centre, and draw the radii to all the important points.
2. Put in the right angles: at the middle of a chord, at the end of a tangent.
3. Now it’s Pythagoras, or tan, or angles in a triangle. Nothing else is needed.
