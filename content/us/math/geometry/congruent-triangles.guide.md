## How many sticks do you need?

Give three sticks of 5, 6, and 8 inches to ten people, and ask them to build a triangle. All ten triangles will be the same. Nobody can build a second kind. That is **SSS**.

Now give them only the instruction "angles 40°, 60°, 80°". Some will build a small triangle and some a huge one. The shape is right, but the size is open. That is why **AAA** proves nothing about congruence.

So a shortcut is a set of instructions that leaves no choice. Think of it as a message to a friend on the phone: is it enough to draw exactly my triangle?

## Read the picture in the right order

Mark what you know. Then walk around the triangle, corner, side, corner, side, and say the letters in the order in which you meet them.

| You meet | Shortcut | Proof? |
| side, angle, side | SAS | yes, the angle is between |
| angle, side, angle | ASA | yes, the side is between |
| angle, angle, side | AAS | yes |
| side, side, angle | SSA | **no** |

AAS works because two angles give you the third for free. Then the side is between two known angles again, and it is ASA.

## Why SSA fails

!geo A=0,0 B=4.6,3.1 C=3,0 D=6.2,0 -E=8,0 AB BC BD AE <EAB:34° BC*1 BD*1 | Angle A, side AB, and the short side are given. The short side can end at C or at D.

The side from B swings like a door. It can touch the ground in two places, so two different triangles have the same angle and the same two sides. Your friend on the phone would have to guess.

There is one exception. If the angle is a **right** angle, the door touches the ground only once on the correct side. This special case has its own name, HL: hypotenuse and leg. Before you write HL, make sure that the right angle is really given.

## Parts that are not marked

Test pictures usually show two marked pairs, and the third one is hidden. Look for three things.

- A **shared side**. It belongs to both triangles, so it is equal to itself. Reason: Reflexive Property.
- **Vertical angles**, where two lines cross like an X or a bow tie.
- **Parallel lines**. They give you equal alternate interior angles.

::: The bow tie
? AE = CE and BE = DE. The segments AC and BD cross at E. Are triangles ABE and CDE congruent?
Side: AE = CE. Side: BE = DE.
Angle between them: ∠AEB and ∠CED are vertical angles.
= Yes, by SAS
:::

!geo A=0,3 B=1,0 C=6,0.6 D=5,3.6 E=3,1.8 AC BD AB CD AE*1 EC*1 BE*2 ED*2 <AEB <CED | The equal angles at E are not marked in most problems. You have to notice them.

## The order of the letters is a code

△ABC ≅ △PQR is not just a sentence with six letters. It says: A fits on P, B on Q, C on R. So you can read all six equal pairs without a picture.

::: Decode it
? △KLM ≅ △TSR. Which side is equal to KM? Which angle is equal to ∠S?
K is first and M is third. First and third on the other side: T and R.
S is second, so it belongs to L.
= KM = TR, and ∠S = ∠L
:::

You may rearrange the letters, but only in both names at the same time. △MKL ≅ △RTS is correct as well.

## After the proof comes the prize

Once two triangles are congruent, **all** their parts agree, also those that you did not use. This is called CPCTC: corresponding parts of congruent triangles are congruent. It always comes **after** the proof, never as one of its reasons.

::: Prove, then use
? AB ∥ DC and AB = DC. Prove that AD = CB.
Draw the diagonal AC.
AB = DC is given. AC = AC, shared side.
∠BAC = ∠DCA, alternate interior angles.
So △BAC ≅ △DCA by SAS.
= AD = CB, by CPCTC
:::

With numbers it looks like this. △ABC ≅ △DEF, AB = 5x − 4, and DE = 3x + 10. Since A and B belong to D and E, 5x − 4 = 3x + 10, so x = 7, and both sides are 31.

## Plan before you write

1. Which two triangles contain the parts that I must prove? Shade them.
2. Which three pairs do I already have? Count the hidden ones.
3. Do they form SSS, SAS, ASA, AAS, or HL?
4. Only two pairs? Then the third is a shared side, vertical angles, or something with parallel lines.

If you still find only SSA, look again. There is almost always one more angle or side that you have missed.

## A bridge without a tape measure

A story says that a soldier once measured a river with this. He stood on the bank, looked at the far side, and pulled down his cap until its edge touched the far bank. Then he turned around without moving his head, and saw where the edge of the cap touched the ground on his own side. That distance he could walk. Same height, same angle at the eye, a right angle at his feet: ASA. Two congruent triangles, one over the water and one on dry land.
