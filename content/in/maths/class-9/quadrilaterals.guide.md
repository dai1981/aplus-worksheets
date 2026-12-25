## The cot that went crooked

An old cot leans to one side. All four sides still have their length, but the corners are no longer square. It was a rectangle, now it is a parallelogram. What has changed, and what has stayed? That is the question of this chapter.

Stayed: opposite sides equal and parallel. Changed: the angles and the diagonals. One diagonal has grown and the other has shrunk. A carpenter checks a frame by measuring both **diagonals**. If they are equal, the frame is square again.

## One line proves nearly everything

Draw the diagonal AC in a parallelogram ABCD.

!geo A=0,0 B=6,0 C=8,3.5 D=2,3.5 [ABCD] AB*1 BC*2 CD*1 DA*2 ~AC | The diagonal makes two congruent triangles.

∠BAC = ∠DCA and ∠BCA = ∠DAC (alternate angles, because the sides are parallel). AC is common. So △ABC ≅ △CDA by ASA. Now harvest by CPCT:

- AB = CD and BC = DA: opposite sides are equal
- ∠B = ∠D: opposite angles are equal

Neighbouring angles are co-interior, so they add up to 180°. With one angle you know all four: 70°, 110°, 70°, 110°.

For the diagonals look at the triangles AOB and COD, where O is the crossing point. AB = CD, and there are two pairs of alternate angles. ASA again, so AO = CO and BO = DO. **The diagonals of a parallelogram bisect each other.**

::: Half and whole
? The diagonals of parallelogram ABCD meet at O. AO = 9 cm, BO = 8 cm.
AC = 2 × 9 and BD = 2 × 8
= AC = 18 cm, BD = 16 cm
:::

## The family tree

| Figure | Diagonals bisect each other | Extra |
| parallelogram | yes | nothing more |
| rectangle | yes | they are equal |
| rhombus | yes | they cross at 90° |
| square | yes | equal and at 90° |

A square is a rectangle **and** a rhombus. So everything that is true for one of them is true for the square. The other way round it is false.

::: The side of a rhombus
? The diagonals are 18 cm and 24 cm
Halves: 9 and 12, with a right angle between them
Side^2 = 81 + 144 = 225
= 15 cm
:::

::: An angle in a rhombus
? The diagonals meet at E, ∠ABE = 46°
∠AEB = 90°
∠BAE = 90° − 46°
= 44°
:::

## How to prove "it is a parallelogram"

Any **one** of these is enough:

1. both pairs of opposite sides are equal
2. both pairs of opposite angles are equal
3. the diagonals bisect each other
4. **one** pair of sides is equal and parallel

Number 4 is the fastest, and it is forgotten most often.

## The Mid-point Theorem

!geo A=2,5 B=0,0 C=7,0 D=1,2.5 E=4.5,2.5 F=8,2.5 [ABC] AB AC BC DE ~EF ~CF | D and E are mid-points. DE is lengthened by itself to F.

**DE is parallel to BC and half as long.** Proof: lengthen DE to F so that EF = DE. In the triangles ADE and CFE we have AE = CE, DE = FE and equal vertically opposite angles at E. So they are congruent (SAS). Then CF = AD = DB, and ∠ADE = ∠CFE are alternate angles, so CF is parallel to AB. By rule 4, DBCF is a parallelogram. So DF is parallel to BC and DF = BC. DE is half of DF. Done.

The **converse** is just as useful: a line through the mid-point of one side, parallel to a second side, meets the third side at its mid-point.

A surprise: take any four-sided figure, even a crooked one, and join the mid-points of its sides. You always get a parallelogram. Draw a diagonal and use the theorem twice. Can you finish the proof?

## Careful here

- "The diagonals of a parallelogram are equal." Only in a rectangle.
- "The diagonals of a rectangle halve the angles." Only in a square.
- Angle sum of a quadrilateral: 360°, two triangles. Given 84°, 97° and 51°, the fourth is 128°.
- In "DE = {1/2}BC" the short one is DE. Check that your answer is sensible in the picture.

## With a strip of paper

Cut any paper triangle. Fold the top corner down to the base so that the crease is parallel to the base. The crease runs through two mid-points and is half as long as the base. Unfold and measure. Then let the child explain the proof to you with the paper in hand.
