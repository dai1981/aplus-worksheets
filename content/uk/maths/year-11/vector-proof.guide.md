## Geometry without angles

Usually you prove that two lines are parallel with angles. With vectors you don’t need any. You walk from place to place, write down your route, and the algebra tells you the rest.

The question gives you two "basic steps", **a** and **b**. With these two you can reach every point on the page. It’s like a town with streets in only two directions.

## Walk where there are roads

You want to go from A to B. But there’s no road that you know, except through O. So: A → O → B.

**AB = −a + b.** Backwards along **a** is −**a**.

!draw 430 200 ; - 40,165 90,35 G 3 ; - 40,165 270,165 O 3 ; - 90,35 270,165 B 3 ; > 40,165 68,92 G ; > 40,165 165,165 O ; > 90,35 185,103.6 B ; t 26 178 "O" 17 ; t 84 24 "A" 17 ; t 284 176 "B" 17 ; t 48 92 "a" 19 G ; t 165 186 "b" 19 O ; t 200 86 "−a + b" 17 B | Two known roads, and one that you’ve just found.

::: Every route gives the same
? OABC is a parallelogram with OA = **a** and OC = **c**. Find OB, AC and the vector from B to the middle M of OA.
OB = **a** + **c**
AC = −**a** + **c**
BM = BA + AM = −**c** − {1/2}**a**
= **a** + **c**, **c** − **a**, −{1/2}**a** − **c**
:::

If you go another way, you must get the same result. That’s a free check.

## Ratios: how much of the way?

AP : PB = 2 : 3 means 2 of **5** parts. AP = {2/5}AB, and not {2/3}!

::: A point on the way
? OA = **a**, OB = **b**, AP : PB = 2 : 3. Find OP.
AB = **b** − **a**
OP = OA + AP = **a** + {2/5}(**b** − **a**)
= {3/5}**a** + {2/5}**b**
:::

The two fractions add up to 1. That’s always so if P lies on the line AB. And P is nearer to A, so A has the larger share.

## Parallel

Two vectors are parallel if one is a *multiple* of the other. So **factorise**, until you can see it.

::: The midpoint theorem
? In triangle OAB, M is the midpoint of OA and N the midpoint of OB. Prove that MN is parallel to AB and half as long.
OA = 2**a**, OB = 2**b** (so there are no fractions)
AB = −2**a** + 2**b** = 2(**b** − **a**)
MN = MO + ON = −**a** + **b**
= AB = 2MN. So they’re parallel, and MN is half as long. ∎
:::

Four lines, for *all* the triangles in the world.

The final sentence has two parts: "AB is a multiple of MN, **so** they are parallel." Without the "so" it isn’t a proof but a calculation.

## On one line

Three points A, B, C are **collinear** if AB and BC are parallel **and** have the point B in common. Two parallel lines through the same point are the same line.

::: Is X on the line?
? OA = **a**, OB = **b**. P is the point with OP = 2**a**, M is the midpoint of AB, and N lies on OB with ON : NB = 2 : 1. Show that P, M and N lie on one line.
OM = {1/2}**a** + {1/2}**b** and ON = {2/3}**b**
PM = OM − OP = −{3/2}**a** + {1/2}**b** = {1/2}(−3**a** + **b**)
PN = ON − OP = −2**a** + {2/3}**b** = {2/3}(−3**a** + **b**)
= Both are multiples of −3**a** + **b**, and P is on both. So the points are collinear. ∎
:::

Take the *same* bracket out of both. That’s the whole art.

::: What’s the ratio?
? And how is PM : MN in this case?
PM is {1/2} and PN is {2/3} of the same vector. MN = {2/3} − {1/2} = {1/6}
{1/2} : {1/6}
= 3 : 1
:::

## Any quadrilateral at all

Draw a quadrilateral, as crooked as you like. Mark the middles of the four sides, and join them. You’ll always get a **parallelogram**! (Pierre Varignon noticed that, and it was published in 1731.)

::: Prove it
? The sides are 2**a**, 2**b**, 2**c** and 2**d**, one after the other, all the way round.
Once round, you’re back: 2**a** + 2**b** + 2**c** + 2**d** = 0. So **a** + **b** = −(**c** + **d**).
From the middle of the first side to the middle of the second: **a** + **b**.
From the middle of the third to the middle of the fourth: **c** + **d**.
= The same length, opposite directions. So two sides are parallel and equal: a parallelogram. ∎
:::

Try it. Even if the quadrilateral has a dent, or if its corners don’t lie on the same table!

## Write them properly

In a book vectors are **bold**. By hand you can’t do that, so you underline them: a with a line below. If you leave the line out, you may lose a mark. AB gets an arrow on top. And in a *ratio* like 3 : 1 there are no vectors any more, only numbers.

## Plan

1. Look at what you’re given. Choose your two basic steps.
2. Write AB (or whichever line is divided) first. You’ll nearly always need it.
3. For each point you need: a route from O.
4. Then the vector you’re asked about: *end minus start*.
5. Simplify, factorise, and write the sentence.

Stuck? You’ve probably forgotten the ratio, or turned it round. Go back to the picture, and ask: from which end am I coming?
