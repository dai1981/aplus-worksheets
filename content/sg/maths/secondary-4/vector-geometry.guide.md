## Proofs without angles

In Secondary 3 you proved that lines are parallel by looking for equal angles. Vectors do it by calculation. You walk through a figure along known roads, add them up, and read the result.

**The rule of the road:** AC = AB + BC. The inner letters meet and disappear. Any detour from A to C gives the same vector.

## First worked figure

!draw 340 190 ; > 60,150 280,150 ; > 60,150 140,30 ; - 280,150 140,30 K 3 ; - 60,150 192,75 B 3 ; o 192 75 5 K ; o 60 150 4 K ; t 48 164 "O" 16 ; t 294 162 "A" 16 ; t 134 20 "B" 16 ; t 206 66 "P" 16 ; t 170 170 "a" 17 R ; t 84 88 "b" 17 R | OA = a, OB = b

::: Midpoint, proved
? M is the midpoint of AB. Express OM with a and b.
AB = AO + OB = −a + b
AM = {1/2}(b − a)
OM = OA + AM = a + {1/2}b − {1/2}a
= {1/2}(a + b)
:::

::: Point that divides
? P lies on AB with AP : PB = 2 : 1. Find OP.
AP is {2/3} of AB (2 parts out of 3)
OP = a + {2/3}(b − a)
= {1/3}a + {2/3}b
:::

P is nearer to B, so there is more b in the answer. A quick test of your result: the two fractions add up to 1 if P lies on the line AB.

## What the result tells you

| You find | You conclude |
| XY = kUV | XY is parallel to UV and k times as long |
| XY = kXZ | X, Y, Z lie on one line (common point X) |
| XY = UV | XYVU is a parallelogram |

Always write both parts of the reason: "XY = 2XZ, so they are parallel, **and** X is a common point, so X, Y, Z are collinear."

## The midpoint theorem in three lines

::: Proof
? M and N are the midpoints of OA and OB. Show that MN is parallel to AB and half as long.
MN = MO + ON = −{1/2}a + {1/2}b
= {1/2}(b − a)
= {1/2}AB. That was all.
:::

::: Varignon’s surprise
? Join the midpoints P, Q, R, S of the sides of **any** quadrilateral ABCD. What figure do you get?
PQ = {1/2}AB + {1/2}BC = {1/2}AC
SR = {1/2}AD + {1/2}DC = {1/2}AC
PQ = SR
= always a parallelogram
:::

Try it with a crooked quadrilateral on squared paper. It works even if the figure has a dent.

## Collinear

::: Show that they lie on a line
? OA = a, OB = b. C is on OA extended with OC = 3a. D is the midpoint of AB. E lies on OB with OE = {3/5}b. Show that C, D, E are collinear.
OD = {1/2}a + {1/2}b
CD = −3a + {1/2}a + {1/2}b = −{5/2}a + {1/2}b
CE = −3a + {3/5}b
CE = {6/5}CD, because {6/5} × {5/2} = 3 and {6/5} × {1/2} = {3/5}
= CE is parallel to CD with the common point C, so C, D, E are collinear.
:::

A good order: write each vector with only a and b, factor out, compare.

## Area ratios at the end

The last part is often "Find the ratio of the areas". Here vectors help only to find length ratios. Then use what you know: triangles with the **same height** have areas like their bases, similar triangles like the **squares**.

::: Same height
? In the figure above, AP : PB = 2 : 1. Find area OAP : area OPB and area OAP : area OAB.
Same height from O onto AB
= 2 : 1 and 2 : 3
:::

::: Similar
? M and N are midpoints of OA and OB. Find area OMN : area of the trapezium MABN.
Triangles OMN and OAB: 1 : 4
= 1 : 3
:::

## Two unknowns

If a and b are not parallel, then ha + kb = 3a − 2b can only mean h = 3 and k = −2. You compare the numbers in front, as with matrices.

::: Where do they cross?
? In △OAB, M is the midpoint of OB and N the midpoint of AB. AM and ON cross at X. Find OX.
OX = h × {1/2}(a + b)
OX = a + k(−a + {1/2}b) = (1 − k)a + {k//2}b
{h//2} = 1 − k and {h//2} = {k//2}, so k = {2/3}, h = {2/3}
= OX = {1/3}(a + b)
:::

So the medians cut each other in the ratio 2 : 1. The point X is the centre of gravity of the triangle: you can balance a cardboard triangle on a pencil there.

## Common mistakes

1. AB = a − b. It is −a + b.
2. 2 : 1 turned into {1/2} instead of {2/3}
3. "Parallel" without "and has a common point"

## Check yourself

Use OA = 2a and OB = 6b.

1. Find AB.
2. Q lies on AB with AQ : QB = 1 : 3. Find OQ.
3. R is on OB with OR = 2b. Find AR.
4. T is the point with OT = 4a − 6b. Show that T, A and B are collinear.

*(1: −2a + 6b. 2: 1.5a + 1.5b. 3: −2a + 2b. 4: TA = −2a + 6b = AB, and A is a common point)*
