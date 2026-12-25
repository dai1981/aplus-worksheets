## How little is enough?

You phone a friend and want her to draw exactly your triangle. How many facts must you tell? All six, three sides and three angles? No, **three** well-chosen facts are enough. Which three, that is the question of the congruence tests.

| Test | You know |
| SSS | three sides |
| SAS | two sides and the angle **between** them |
| AAS | two angles and one side, in matching position |
| RHS | right angle, hypotenuse, one more side |

## Why SSA is missing

!draw 340 150 ; - 20,130 320,130 K 3 ; - 40,130 190,30 K 3 ; - 190,30 130,130 R 3 ; - 190,30 250,130 B 3 ; t 104 78 "10" 15 ; t 146 88 "7" 15 R ; t 236 82 "7" 15 B ; t 76 124 "∠A" 13 ; t 190 22 "B" 15 ; t 130 147 "C" 15 ; t 250 147 "C'" 15 | The same angle A, the same sides 10 and 7, but two different triangles

If the angle is not between the two sides, the side of 7 can swing to two places. So "two sides and an angle" is not enough unless the angle is the included one. Only when it is a right angle does the swing give one triangle: RHS.

And AAA? All triangles with 60°, 60°, 60° have the same shape, from a stamp to a stadium. AAA fixes the shape, not the size. So it is a test for **similarity**.

## Write a proof

::: Format of a congruence proof
? ABCD is a parallelogram. Its diagonals meet at M. Prove that △ABM ≡ △CDM.
AB = CD (opp. sides of a parallelogram)
∠MAB = ∠MCD (alt. ∠s, AB // DC)
∠MBA = ∠MDC (alt. ∠s, AB // DC)
= △ABM ≡ △CDM (AAS)
:::

And now you harvest: AM = CM and BM = DM. So the diagonals of **every** parallelogram cut each other in half. You used this fact since Secondary 1; here is its proof.

Three lines, three reasons, one test. Do not use what you want to prove.

::: Isosceles triangles, proved
? AB = AC. Prove that ∠B = ∠C.
Let M be the midpoint of BC.
AB = AC (given), BM = CM (M is the midpoint), AM is common.
△ABM ≡ △ACM (SSS)
= So ∠B = ∠C
:::

## Similarity tests

| Test | You show |
| AA | two pairs of equal angles (the third follows) |
| SSS | three pairs of sides in the same ratio |
| SAS | two pairs in the same ratio, included angles equal |

::: With ratios
? △ABC: 6, 9, 12 cm. △PQR: 8, 12, 16 cm. Similar?
{8/6}, {12/9}, {16/12} are all {4/3}
= Yes (SSS), factor {4/3}
:::

::: Two triangles sharing an angle
? D is on AB and E is on AC. AD = 4, DB = 5, AE = 6 and AC = 13.5. Is DE // BC?
{AD//AB} = {4/9} and {AE//AC} = {6/13.5} = {4/9}, ∠A is common
△ADE is similar to △ABC (SAS), so ∠ADE = ∠ABC
= Yes: corresponding angles are equal, so DE // BC
:::

## The butterfly and the turned triangle

- Butterfly: AB // DC, and AC and BD cross at X. Then △ABX and △CDX are similar.
- Turned: D on AB, E on AC, but ∠ADE = ∠ACB (not ∠ABC!). Then D matches C, and E matches B.

::: Turned
? In that figure AD = 5, AC = 10 and AB = 12. Find AE.
△ADE is similar to △ACB: {AE//AB} = {AD//AC}
AE = 12 × {5/10}
= 6
:::

Write the letters in matching order, and the equation writes itself.

## A height hidden in a right angle

::: Three similar triangles
? In △ABC, ∠C = 90° and CD is perpendicular to AB. AD = 4 cm, DB = 9 cm. Find CD.
∠ACD = 90° − ∠A = ∠B, so △ACD is similar to △CBD.
{CD//DB} = {AD//CD}, CD^2 = 36
= 6 cm
:::

With the same figure you can prove Pythagoras: AC^2 = AD × AB and BC^2 = DB × AB. Added: AC^2 + BC^2 = AB × (AD + DB) = AB^2.

## Common mistakes

1. "SAS" written although the angle is not included
2. "Equal" because it looks equal in the drawing
3. Reasons missing. An unproved line earns nothing.

## Check yourself

1. Two right-angled triangles have hypotenuse 10 and one side 6 each. Congruent? Which test?
2. A square ABCD has points P on AB and Q on BC with BP = CQ. Prove that △BCP ≡ △CDQ.
3. Butterfly with AB = 6, DC = 9 and AX = 4. Find CX.

*(1: yes, RHS. 2: BC = CD, ∠B = ∠C = 90°, BP = CQ, SAS. 3: 6)*
