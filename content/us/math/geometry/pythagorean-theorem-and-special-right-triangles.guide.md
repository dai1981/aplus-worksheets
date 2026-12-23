## First find the hypotenuse

The formula has three letters, and only c has a special place. It must be the side **opposite the right angle**, which is also the longest one. In a crooked drawing, start at the right angle and look straight across.

- The hypotenuse is missing: square, **add**, take the root.
- A leg is missing: square, **subtract**, take the root.

::: A leg is missing
? The hypotenuse is 14 and one leg is 6. Find the other leg.
196 − 36 = 160.
√160 = √(16 × 10).
= 4√10, about 12.6
:::

Is 12.6 possible? It must be shorter than the hypotenuse, 14. Yes. If you had added, you would get 15.2, a leg that is longer than the hypotenuse. This check takes one second.

## Why it is true: one line, three triangles

There are hundreds of proofs. This one uses nothing but similar triangles. Draw the altitude from the right angle down to the hypotenuse.

!geo A=0,0 B=6.25,0 C=2.25,3 D=2.25,0 [ABC] AC:b BC:a ~CD AD:q DB:p <ACB <CDB | D cuts the hypotenuse c into the two pieces q and p.

Triangle BDC has a right angle, and it shares the angle at B with the big triangle ABC. Two equal angles are enough: the triangles are similar. The same is true for triangle ADC, which shares the angle at A.

1. Compare BDC with ABC, first the two hypotenuses, then the two legs at B: {a//c} = {p//a}, so a^2 = pc.
2. Compare ADC with ABC in the same way, with the legs at A: {b//c} = {q//b}, so b^2 = qc.
3. Add both lines: a^2 + b^2 = pc + qc = c(p + q).
4. But p + q is the whole hypotenuse, c. So a^2 + b^2 = c × c = **c^2**.

Try it with the triangle 3, 4, 5. The pieces are 9 ÷ 5 = 1.8 and 16 ÷ 5 = 3.2, and together they are 5.

The proof also shows where the right angle is needed. Without it, the small triangles would not be similar to the big one, and step 1 would fail.

## Triples save time

If three whole numbers fit, their multiples fit too.

| Basic triple | Doubled | Times 3 | Times 5 |
| 3, 4, 5 | 6, 8, 10 | 9, 12, 15 | 15, 20, 25 |
| 5, 12, 13 | 10, 24, 26 | 15, 36, 39 | 25, 60, 65 |
| 8, 15, 17 | 16, 30, 34 | 24, 45, 51 | 40, 75, 85 |
| 7, 24, 25 | 14, 48, 50 | 21, 72, 75 | 35, 120, 125 |

But be careful: 3 and 5 as **legs** do not give 4. The 5 must be the hypotenuse.

## Acute, right, or obtuse

Think of two sticks of 6 and 8, joined at one end like a hinge. At a right angle, the open ends are 10 apart. Open the hinge wider, and the distance grows: obtuse. Close it, and the distance shrinks: acute.

::: Compare the squares
? Sides 7, 9, and 12: which kind of triangle?
Longest side: 12^2 = 144.
The others: 49 + 81 = 130.
144 is more than 130.
= obtuse
:::

Before you start, make sure that the three sides form a triangle at all. For 4, 5, and 10 the test would say "obtuse", but there is no such triangle.

## Half a square

Cut a square along its diagonal. You get a right triangle with two equal legs and two angles of 45°. If the leg is 1, the hypotenuse is √(1 + 1) = √2. So for any size:

leg × √2 = hypotenuse, and hypotenuse ÷ √2 = leg.

::: From long to short
? The hypotenuse of a 45°-45°-90° triangle is 10. Find a leg.
10 ÷ √2 = {10√2//2}.
= 5√2, about 7.1
:::

If the hypotenuse already has a √2, it just disappears: a hypotenuse of 9√2 has legs of 9.

## Half an equilateral triangle

Take an equilateral triangle with sides of 2 and cut it down the middle.

!geo A=0,0 B=1,0 C=1,1.732 -D=2,0 [ABC] AB:1 BC:√3 AC:2 ~BD ~CD <BAC:60° <ACB:30° <CBA | The dashed half shows why the short leg is exactly half of the hypotenuse.

You do not have to learn the three numbers 1, √3, 2 by heart. Draw this picture, and they are there. The short side is always opposite the small angle.

Always go through the **short leg**. It is the bridge between the two others.

| Given | First step | Second step |
| short leg 7 | × 2 = 14, hypotenuse | × √3 = 7√3, long leg |
| hypotenuse 22 | ÷ 2 = 11, short leg | × √3 = 11√3, long leg |
| long leg 6√3 | ÷ √3 = 6, short leg | × 2 = 12, hypotenuse |
| long leg 12 | ÷ √3 = 4√3, short leg | × 2 = 8√3, hypotenuse |

The last row is the hardest: 12 ÷ √3 = {12√3//3} = 4√3.

Do not mix up the two special triangles. √2 belongs to 45°, where two sides are equal. √3 belongs to 30° and 60°. A 30°-60°-90° triangle has three different sides.

## Hidden right triangles

There is often no right triangle in the question, only a word that means one: a wall and the ground, north and east, the diagonal of a screen, the height of a triangle.

::: The height of an equilateral triangle
? The sides are 12 in. How large is the area?
The height cuts it into two 30°-60°-90° triangles with a short leg of 6.
Height: 6√3. Area: 12 × 6√3 ÷ 2.
= 36√3, about 62.4 square inches
:::

::: Through a box
? A box is 3 ft by 4 ft on the ground and 12 ft high. How long a pole fits inside, from corner to corner?
Diagonal of the bottom: 5.
Now a second right triangle with the legs 5 and 12.
= 13 ft
:::

## Where the rope comes from

If you want a true right angle for a garden bed, tie 13 knots in a rope at equal distances, so that there are 12 spaces between them. Lay it out as a triangle with sides of 3, 4, and 5 spaces. By the **converse** of the theorem, the angle between 3 and 4 is a right angle. Builders still do it with a tape measure: 3 feet along one wall, 4 feet along the other, and then the diagonal must be 5 feet. If it is not, the corner is crooked.
