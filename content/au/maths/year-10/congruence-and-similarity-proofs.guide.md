## "But you can see it!"

Two angles in a drawing look the same. Isn't that enough? No. Your drawing shows *one* triangle, and your pencil line's half a millimetre thick. A **proof** is about *all* triangles at once, and forever. It's a chain in which each link hangs on the one before.

Every line has two parts: **what** and **why**.

| Statement | Reason |
| AB = AC | given |
| ∠ABD = ∠ACD | proved above |
| AD = AD | common side |
| ∠APB = ∠CPD | vertically opposite |
| ∠DAC = ∠BCA | alternate angles, AD ∥ BC |

Without the "why", it's only a claim. And never use what you want to prove as a reason. That goes round in a circle.

## The plan comes first

Don't start writing straight away. Go backwards:

1. What do I want to show? *Two sides are equal.*
2. In which two triangles are they?
3. Which test could fit: SSS, SAS, AAS or RHS?
4. What have I got already? What's still missing? Can I find it with parallel lines, a common side or a radius?

Mark everything you know in colour in the drawing. Often you'll see the triangles only then.

## A first proof

!geo A=0,0 B=6,0 C=2,3 D=8,3 M=4,1.5 AB CD AD BC | AB ∥ CD and AB = CD. The lines AD and BC cross at M.

::: Prove that M is the midpoint of AD.
? We need AM = DM, so look at triangles ABM and DCM.
AB = DC (given)
∠MAB = ∠MDC (alternate angles, AB ∥ CD)
∠MBA = ∠MCD (alternate angles, AB ∥ CD)
So △ABM ≡ △DCM (AAS)
= AM = DM (matching sides in congruent triangles)
:::

The order of the letters isn't decoration. △ABM ≡ △DCM says: A goes with D, B with C, M with M. Then you can read off the matching sides without looking at the picture.

## Why the base angles are equal

Take an isosceles triangle with AB = AC. Everybody knows that the angles at B and C are equal. But why? The usual proof draws a line down the middle. More than 1600 years ago, Pappus of Alexandria found one that needs no extra line at all.

He compares the triangle *with itself*, turned over: △ABC with △ACB.

- AB = AC (given)
- AC = AB (given)
- ∠BAC = ∠CAB (it's the same angle)

So △ABC ≡ △ACB by SAS, and that's why ∠B = ∠C. Finished! Read it again slowly. It's as short as a proof can be, and nothing's missing.

## Proving with similarity

For similar triangles, two equal angles are enough. Then you can write down equal ratios.

**The midsegment.** Join the midpoints of two sides of a triangle. The line's always parallel to the third side and exactly half as long.

!geo A=2,5 B=0,0 C=7,0 M=1,2.5 N=4.5,2.5 [ABC] AB BC CA MN | M and N are the midpoints of AB and AC.

::: Prove it.
? AM is half of AB, and AN is half of AC.
{AM//AB} = {AN//AC} = {1/2}
∠A is common to both.
So △AMN ||| △ABC (SAS), scale factor {1/2}
= MN = {1/2}BC. Also ∠AMN = ∠ABC, and those are corresponding angles, so MN ∥ BC.
:::

In Australia, "similar to" is often written |||, with three upright strokes. "Congruent to" is ≡.

## Pythagoras in four lines

Draw the height from the right angle onto the hypotenuse.

!geo A=0,0 B=10,0 C=3.6,4.8 D=3.6,0 [ABC] AB BC:a CA:b CD <CDB: <ACB: | Right angle at C. D cuts AB = c into two parts.

The two small triangles have each got a right angle and one more angle in common with the large one. So all three are similar!

- From △ACD ||| △ABC: {AD//b} = {b//c}, so b^2 = c × AD
- From △CBD ||| △ABC: {DB//a} = {a//c}, so a^2 = c × DB
- Add: a^2 + b^2 = c × (AD + DB) = c × c = **c^2**

Einstein is said to have liked this kind of proof especially. It shows that Pythagoras' theorem is really a theorem about similarity.

## Calculating with DE ∥ BC

::: Find the sides
? D is on AB, E is on AC, DE ∥ BC. AD = 6, DB = 4, AE = 9, BC = 15. Find DE and EC.
AB = 10, so from large to small: × {6/10}
DE = 15 × 0.6 = 9
AC = 9 ÷ 0.6 = 15, EC = 15 − 9 = 6
= DE = 9, EC = 6
:::

Shortcut: AD : DB = AE : EC, here 6 : 4 = 9 : 6. But that shortcut is *only* for the pieces of the two sides. For DE and BC you must take the whole of AB.

## Find the mistake

Someone writes: "△PQR has angles of 40°, 60° and 80° and a side of 5 cm. △XYZ has the same angles, and a side of 5 cm too. So they're congruent (AAS)." Is that right?

Not necessarily! The 5 cm might be opposite the 40° angle in one triangle, and opposite the 80° angle in the other. In AAS it has to be the *matching* side. Draw both and measure.

And there are even two triangles that agree in **five** things (three angles and two sides) and aren't congruent. One has sides of 8, 12 and 18. The other's got two of these. Which is the third? (Tip: multiply by 1.5.)

## Paper proof

Cut out any triangle. Fold the top corner down onto the base so that the crease is parallel to the base. Then fold in the other two corners so that all three meet at one point. The three angles make a straight line, and what's left is a rectangle. How long is it, compared with the base? How large, compared with the triangle? You can prove both with the midsegment theorem.

## For parents and carers

A good question for any argument, at school or at the dinner table: "How do you know?" and after the answer again: "And how do you know *that*?" A proof is nothing more than answering this question until there's nothing left to ask.
