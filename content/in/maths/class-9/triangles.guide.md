## Three sticks do not wobble

Join four sticks with pins at the corners. You can push the shape flat. Now join three. Nothing moves. Three side lengths leave only one possible triangle. That is why bridges, cranes and the towers of power lines are full of triangles, and it is the idea behind the **SSS** criterion.

Two triangles are *congruent* if one can be laid exactly on the other, turned or flipped if needed.

## How much must you know?

A triangle has six parts: three sides, three angles. You need only three of them, but not any three.

| Known parts | Enough? | Name |
| 3 sides | yes | SSS |
| 2 sides and the angle between | yes | SAS |
| 2 angles and a side | yes | ASA, AAS |
| right angle, hypotenuse, a side | yes | RHS |
| 3 angles | no | only the same shape |
| 2 sides, angle not between | no | sometimes two triangles |

## See why SSA fails

!geo A=0,0 B=6.93,4 C=3.93,0 D=9.93,0 AB BC*1 BD*1 AD <DAB:30° | AB, the angle at A and the length BC = BD are the same in both triangles. ABC and ABD are different.

From B you swing a stick of the same length. It hits the ground line at two places, C and D. Both triangles have the angle 30°, the side AB and a side of the same length. So "side, side, angle" does not decide. RHS is the one exception: if the angle is 90°, the stick has only one place on each side, and the two are mirror images.

## The order of the letters is information

△ABC ≅ △PQR says A ↔ P, B ↔ Q, C ↔ R. So AB = PQ, BC = QR and ∠C = ∠R. If you write △ABC ≅ △QPR you claim something else. Trick: mark the equal parts in the drawing first, then write the letters in the order of the marks.

::: Find x
? △ABC ≅ △DEF, ∠A = 68°, ∠B = 54°, ∠F = (3x + 31)°
∠C = 180° − 68° − 54° = 58°
∠F belongs to ∠C: 3x + 31 = 58
= x = 9
:::

## A proof you should be able to write

**Angles opposite equal sides are equal.** Given: AB = AC. Draw the bisector of ∠A. It meets BC at D.

!geo A=3,5 B=0,0 C=6,0 D=3,0 [ABC] AB*1 AC*1 BC ~AD | AB = AC, and AD halves the angle at A.

1. AB = AC (given)
2. ∠BAD = ∠CAD (AD is the bisector)
3. AD = AD (common side)
4. So △ABD ≅ △ACD (SAS)
5. Therefore ∠B = ∠C (CPCT)

CPCT means *corresponding parts of congruent triangles*. It is the harvest: first prove the triangles congruent, then pick the part you need. Using CPCT **before** you have proved the congruence is the most expensive mistake in this chapter.

As a gift you also get BD = CD and two right angles at D. The bisector, the median and the height fall together.

The converse is true as well: if ∠B = ∠C, then AB = AC. It needs its own proof, with AAS.

## How to begin a proof

1. Copy the figure and mark what is given in one colour.
2. Write "To prove" and look for two triangles that contain it.
3. Collect free gifts: a common side, vertically opposite angles, alternate angles at parallels.
4. Count: do you have a set from the table?
5. Write each line with its reason.

::: Two crossing lines
? AB and CD meet at O. OA = OB and OC = OD. Show that AC = BD.
OA = OB (given), OC = OD (given)
∠AOC = ∠BOD (vertically opposite)
△AOC ≅ △BOD (SAS)
= AC = BD (CPCT)
:::

## Angles in isosceles triangles

AB = AC and ∠B = 50°. Then ∠C = 50° and ∠A = 80°. But if the **top** angle is 50°, the base angles share 130°: 65° each. Read which angle is given before you subtract.

## Build it, then believe it

Cut drinking straws to 7 cm, 9 cm and 11 cm and put a thread through them. Everybody in the family makes one. Lay them on top of each other: they all fit, some only after flipping. Now use straws of 4 cm, 5 cm and 11 cm. What happens, and why?
