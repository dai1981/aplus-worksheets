## North first

A pilot can’t say "turn a bit to the right". So the whole world has agreed on three rules.

1. Begin at **north**.
2. Go **clockwise**.
3. Use **three figures**: 007°, not 7°.

Why three? On a crackling radio, "zero four five" can’t be mistaken for anything else.

| Direction | Bearing |
| N | 000° |
| NE | 045° |
| E | 090° |
| SE | 135° |
| S | 180° |
| SW | 225° |
| W | 270° |
| NW | 315° |

## Where do I put the protractor?

Look for the word **from**. "The bearing of the lighthouse *from* the ship": stand on the ship. Draw the north line there. Put your protractor there.

!draw 430 200 ; - 90,160 90,40 K 2 ; > 90,60 90,30 K ; - 90,160 260,90 G 3 ; o 90 160 5 K ; o 260 90 5 K ; t 78 182 "ship" 15 ; t 290 112 "lighthouse" 15 ; t 90 20 "N" 15 ; c R 2.5 "M90 115A45 45 0 0 1 131.6 142.9" ; t 138 112 "068°" 15 R ; ~ 260,90 260,20 S 1.5 ; t 330 156 "Stand at the ship," 14 ; t 330 176 "look north, turn right." 14 | The bearing of the lighthouse from the ship is 068°.

If the angle is more than 180° and your protractor is a half circle, measure the *other* side, and take it from 360.

## Back again

The way back is the opposite direction: half a turn. So **add 180° or subtract 180°**, whichever keeps you between 000° and 360°.

::: Return ticket
? You fly from Cardiff on a bearing of 284°. On which bearing do you fly home?
284 − 180
= 104°
:::

Why does it work? The two north lines are *parallel*. The angles are the co-interior and alternate angles that you know. If you can’t remember the rule, draw both north lines, and you’ll see it.

::: A trip with a corner
? A boat sails from A to B on a bearing of 070°, then to C on 160°. How big is the angle ABC?
At B, the way back to A is 070 + 180 = 250°.
The way to C is 160°.
250 − 160
= 90°. So ABC is a right-angled triangle!
:::

## Bearings with a scale

::: Coastguard
? Station P is 10 km due west of station Q. A yacht is on a bearing of 060° from P and 320° from Q. Where is it?
Draw PQ, for example 10 cm for 10 km.
Draw north lines at both. From P draw 060°, from Q draw 320°.
= The yacht is where the lines cross. Measure to find that it’s about 7.8 km from P and 5.1 km from Q.
:::

One bearing gives only a line. Two give a point. That is how sailors found their place for centuries, long before GPS.

## A locus: all the places where...

A **locus** (Latin for "place") is the set of all points that obey a rule. Think of someone moving about, who is not allowed to break it. What path do they leave behind? (Two of them are *loci*.)

| The rule | The path |
| always 3 m from a post | a circle |
| always 3 m from a long wall | a line parallel to the wall |
| as far from A as from B | the perpendicular bisector of AB |
| as far from one line as from the other | the bisector of the angle |

::: The goat
? A goat is tied to the corner of a shed of 4 m by 3 m, on the outside, with a rope of 5 m. What area can it reach?
Three quarters of a circle with radius 5: {3/4} × 25π = 18.75π
Round the 4 m side there is 1 m of rope left: a quarter circle, {1/4}π
Round the 3 m side there are 2 m left: {1/4} × 4π = π
= 20π, about 62.8 m²
:::

Take a string and a book, and try it. You will see the rope bend round the corners.

## With compasses and a ruler

**Perpendicular bisector of AB.** Open the compasses to more than half of AB. Draw arcs from A, above and below. Keep the *same* opening and do it from B. Join the two crossings.

**Bisector of an angle.** Put the point on the corner and draw an arc across both arms. From those two crossings draw two more arcs. Join their crossing to the corner.

Never rub out your arcs! In an exam they are your working.

Why does it work? The arcs make a **rhombus**. And the diagonals of a rhombus cut each other in half at right angles, and they bisect its angles.

## Regions: more than one rule

::: A phone mast
? A mast must be less than 6 km from town A, and nearer to B than to A. Which region is that?
Inside the circle of 6 km around A.
On B’s side of the perpendicular bisector.
= The part that both have in common. Shade it.
:::

"Less than" or "at most" → inside. "More than" → outside. Draw each rule in its own colour, and look for the piece with all the colours.

## Treasure in your garden

Hide something small. Write two rules, such as "3 m from the tree" and "as far from the door as from the gate". Give them to a friend. There may be **two** places that fit. Add a third rule, or let them dig twice!
