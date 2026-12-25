## The ironing board that stays level

Fold an ironing board down for a small person and pull it up for a tall one. At every height the top is parallel to the floor. Nobody checks with a spirit level, because the legs do the geometry.

!draw 320 200 ; - 50,40 270,40 K 4 ; - 40,170 290,170 S 2 ; - 80,40 240,170 G 3 ; - 240,40 80,170 O 3 ; o 160 105 5 K ; t 74 30 "A" 14 ; t 246 30 "B" 14 ; t 160 92 "O" 14 ; t 72 188 "C" 14 ; t 250 188 "D" 14 | The legs AD and BC cross at O

Suppose the bolt O is the midpoint of both legs. Then AO = OD and BO = OC, and the angles at O are vertically opposite, so they are equal. Two sides and the angle between them match: △AOB and △DOC are congruent by **SAS**.

So the angle at A equals the angle at D. Those are alternate angles, and equal alternate angles mean parallel lines. The board is level at **every** height, because we never used a particular angle.

That is what a proof is for. A measurement tells you about one ironing board on one day.

## Which three facts are enough?

A triangle has six measurements: three sides and three angles. You need only three of them, but not any three.

| Test | What must match | Why it works |
| SSS | three sides | a triangle of three rods cannot flex |
| SAS | two sides and the angle **between** them | fix a hinge and the ends are fixed |
| ASA | two angles and the side between them | two lines from fixed points meet once |
| RHS | right angle, hypotenuse, one other side | Pythagoras supplies the third side |

Two angles and a side that is **not** between them also work, since the third angle is then known.

Two sets of three do not work. **AAA** gives the same shape in any size. **SSA**, two sides and an angle that is not between them, can give two different triangles: the short side can swing in or out like a gate.

::: Naming in the right order
? In △PQR and △XYZ, PQ = XY = 6 cm, ∠Q = ∠Y = 50° and QR = YZ = 9 cm. Write the congruence.
The equal angles at Q and Y are between the pairs of equal sides, so SAS.
P matches X, Q matches Y, R matches Z.
= △PQR ≡ △XYZ
:::

Keep the letters in matching order. Then you can read off what else is equal, without looking at the diagram: PR = XZ and ∠R = ∠Z.

## Similar: angles first, then sides in ratio

If two angles of one triangle equal two angles of another, the third pair must match too. The triangles are similar, and their sides are in proportion. That is a theorem on the Junior Cycle list.

Put the matching sides in a table before you write an equation. It is dull and it works.

::: A line parallel to the base
? In △ABC, D is on AB and E is on AC, with DE ∥ BC. AD = 4 cm, DB = 2 cm and DE = 5 cm. Find BC.
△ADE and △ABC share the angle at A, and DE ∥ BC gives equal corresponding angles.
The matching side to AD is the **whole** side AB = 4 + 2 = 6.
Scale factor: 6 over 4 is 1.5
BC = 5 × 1.5
= 7.5 cm
:::

Using 2 over 4 is the classic error here. DB is only a piece of the side and is not a side of either triangle.

## Now loosen the bolt

Real ironing boards often have legs that are not joined at their midpoints. The board still stays level if AO over OD equals BO over OC. Why? The angles at O are equal and the sides around them are in proportion, so the triangles are **similar**. The angles at A and D are still equal, and the rest of the proof is word for word the same.

One idea, two versions: congruent is the special case where the scale factor is 1.

## Setting out a proof

!flow Given: what the question tells you ; To prove: one line ; Steps, each with a reason in brackets ; Conclusion

Reasons are what earn the marks: *(vertically opposite)*, *(alternate angles)*, *(common side)*, *(radii)*. A line without a reason is only a claim.

## Check yourself

1. Two triangles both have angles of 40°, 60° and 80°. Must they be congruent?
2. ABCD is a parallelogram. Which test shows that the diagonal AC cuts it into two congruent triangles, if you use only the parallel sides?
3. A post 1.2 m tall and a wall stand in line with a lamp on the ground. The lamp is 2 m from the post and 5 m from the wall. How high is the shadow of the post on the wall?

*Answers: 1. No, only similar. 2. ASA: alternate angles at both ends of the shared side AC. 3. The scale factor is 2.5, so 3 m.*
