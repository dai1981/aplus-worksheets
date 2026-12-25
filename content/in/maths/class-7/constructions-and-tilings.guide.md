## An eye that needs a middle

Draw an eye: two arcs that meet at the corners. It is easy to draw one arc, but the other should be exactly the same on the other side. Where do you put the needle of the compass? On the line that runs through the middle of the eye, at right angles to it. So you need this line first, and you need it exactly.

## The perpendicular bisector

!draw 320 180 ; c B 2 "M172.7 52.5A100 100 0 0 0 141.6 11.2" ; c O 2 "M147.3 52.5A100 100 0 0 1 178.4 11.2" ; c B 2 "M172.7 127.5A100 100 0 0 1 141.6 168.8" ; c O 2 "M147.3 127.5A100 100 0 0 0 178.4 168.8" ; - 80,90 240,90 K 3 ; - 160,8 160,172 G 2 ; o 80 90 4 B ; o 240 90 4 O ; t 66 95 "P" 14 B ; t 254 95 "Q" 14 O ; t 184 34 "C" 14 ; t 186 156 "D" 14 ; t 172 84 "M" 12 | The same opening of the compass from P and from Q

1. Open the compass to more than half of PQ.
2. Draw an arc from P above the line and one below it.
3. Do the same from Q, **without changing the opening**.
4. Join the two points where the arcs cross.

Why does it work? Remember the chapter on geometric twins.

::: A proof with two pairs of twins
? CP = CQ and DP = DQ, because all four are the same opening.
△CPD ≅ △CQD by SSS (CD is shared), so the angles at C are equal
△CPM ≅ △CQM by SAS (CM is shared)
So PM = QM, and the angles at M are equal; together they are 180°
= M is the middle of PQ, and the line stands at 90°
:::

The line can do even more. **Every** point on it is equally far from P and Q, and no other point is. If a well should be as far from one village as from another, it belongs on this line.

If the opening is too small, the arcs never meet. If it is exactly half of PQ, they only touch at M, and one point is not enough for a line. That is why step 1 says *more* than half.

## Angles without a protractor

Draw a circle round a point O of a ray, and with the same opening go on from the point where the circle cuts the ray. You get a triangle with three equal sides. So the angle at O is **60°**, exactly and without measuring.

All the others are made from it.

| Angle | How |
| 120° | mark the opening twice along the circle |
| 30° | halve 60° |
| 90° | halve the straight angle, or 60° and half of 60° |
| 45° | halve 90° |
| 150° | 90° + 60° |

**To halve an angle**, draw an arc across both arms. From its two ends draw two equal arcs that cross. Join the crossing to the corner. Again there are two congruent triangles by SSS.

**To copy an angle**, draw the same arc across the angle and across a new ray. Measure the gap on the first arc with the compass and carry it over. With equal corresponding angles you can now draw parallel lines through any point. In old temples and mosques, people drew huge patterns in this way with nothing but a peg and a rope.

## Which tiles leave no gap?

Tiles meet at points. Around each point the angles have to make 360°, no more and no less.

| Regular tile | Its angle | Around a point |
| triangle | 60° | 6 fit |
| square | 90° | 4 fit |
| pentagon | 108° | 3 make 324°, a gap of 36° |
| hexagon | 120° | 3 fit |
| octagon | 135° | 2 make 270°, a gap of 90° |

From seven sides on, three tiles are already too much. So only three regular tiles can do it alone. Bees chose the hexagon. In the gap between two octagons fits a square: look at old floors.

A tile need not be regular. **Any** triangle works: turn a copy by 180° and you have a parallelogram, and those fill a floor in strips.

## Dominoes on a grid

Can a grid be covered with tiles of 2 by 1 squares? If one side is even, simply lay all of them in that direction. If both sides are odd, as with 5 by 7, there are 35 squares, and no number of dominoes covers 35.

Now it becomes interesting. Take away two **opposite corners** of an 8 by 8 board.

::: Sixty-two squares left
? 62 is even. Can 31 dominoes cover them?
Colour the board like a chessboard. Opposite corners have the same colour
So 32 squares of one colour are left and only 30 of the other
Every domino covers one of each colour
= No, it is impossible
:::

Nobody has to try all the ways of laying them. A colour was enough for the proof.

## Seven pieces and one question

Cut a **tangram** out of a square card. All seven pieces together make a square, a house, a swan and hundreds of other figures. Which of them can tile a table on its own if you have many copies? Try the parallelogram first. Then invent a tile of your own: cut a piece out of one side of a square and stick it to the opposite side. Why does the new shape still fit?
