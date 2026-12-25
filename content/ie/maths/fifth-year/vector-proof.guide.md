## A surprise in every four-sided figure

Draw any quadrilateral at all. Make it as crooked as you like. Mark the midpoint of each side and join the four midpoints in order.

!draw 340 220 ; p H+G 40,180 90,40 260,20 310,150 ; p W+O 65,110 175,30 285,85 175,165 ; o 65 110 4 K ; o 175 30 4 K ; o 285 85 4 K ; o 175 165 4 K ; t 28 192 "A" 15 ; t 82 32 "B" 15 ; t 270 16 "C" 15 ; t 322 160 "D" 15 ; t 52 106 "P" 14 ; t 175 20 "Q" 14 ; t 300 82 "R" 14 ; t 175 186 "S" 14 | The shape in the middle always turns out the same

You get a parallelogram. Every time. With coordinates or congruent triangles the proof is a page long. With vectors it takes three lines, and it will come at the end.

## A vector is a journey

A vector says how far and in which direction, and nothing about where you started. So there are only two rules.

- **Join journeys:** AB + BC = AC. The second starts where the first one ended.
- **Turn round:** BA = −AB.

To find an unknown vector, walk there along roads whose names you know. If OA = a and OB = b, then to get from A to B you go back to O and out again:

AB = −a + b, or b − a

Finish minus start. Write that at the top of the page and half of all sign errors never happen.

::: Part of the way
? OA = a and OB = b. P is on AB with AP : PB = 2 : 3. Find OP.
The ratio 2 : 3 makes 5 parts, so AP is {2/5} of AB.
OP = OA + {2/5}AB = a + {2/5}(b − a)
= {3/5}a + {2/5}b
:::

2 : 3 does not mean two thirds. That slip costs more marks here than anything else. And do you see that the two fractions add up to 1? It is always so if P is on the line AB, and it makes a good check.

## What a proof can use

| You have shown | You may conclude |
| XY = k × ZW, k a number | XY and ZW are parallel, and XY is k times as long |
| XY = k × YZ | X, Y and Z are in one straight line, since Y is shared |
| XY = ZW | parallel **and** equal, so XYWZ is a parallelogram |

The middle row needs both parts: parallel, and a common point. Two parallel lines that never meet prove nothing about points in a line.

::: Three points in line
? OA = 2a, OB = 3b and M is the midpoint of AB. N is such that ON = 3a + {9/2}b. Show that O, M and N are in line.
AB = 3b − 2a
OM = 2a + {1/2}(3b − 2a) = a + {3/2}b
Compare: 3 × OM = 3a + {9/2}b, which is ON
= ON = 3 OM, with O in common, so O, M and N are collinear
:::

End with the sentence. The calculation without its conclusion is an unfinished proof.

## The midpoint theorem

In △OAB let M be the midpoint of OA and N the midpoint of OB. Then OM is half of a and ON is half of b, so

MN = {1/2}b − {1/2}a = {1/2}(b − a) = {1/2}AB

In one line we have both facts: MN is parallel to AB **and** half as long.

## Back to the quadrilateral

Let the four corners be A, B, C and D, with midpoints P on AB, Q on BC, R on CD and S on DA. Draw the diagonal AC.

- In △ABC the points P and Q are midpoints, so PQ = {1/2}AC.
- In △ACD the points S and R are midpoints, so SR = {1/2}AC.
- Therefore PQ = SR: parallel and equal. PQRS is a parallelogram. ∎

It does not matter whether the corners stick out or in. It even works if A, B, C and D are not in one plane, for a bent piece of wire, and with other methods that would be very unpleasant to prove. The result is named after Pierre Varignon, who published it about 300 years ago.

## Is this on my course?

Vectors are not on the Leaving Certificate Mathematics course. They are used in **Applied Mathematics** and in Physics. But the theorem about midpoints and the idea of dividing a line in a ratio are in Mathematics, and you now have a second way to see them.

## Check yourself

1. OA = a, OB = b. P is on AB with AP : PB = 1 : 3. Find OP.
2. PQ = 4a − 6b and RS = −2a + 3b. What do you know about the two lines?
3. When is the inner shape PQRS a rhombus? Look at the diagonals of ABCD.

*Answers: 1. Three quarters of a plus one quarter of b. 2. Parallel, in opposite directions, and PQ is twice as long. 3. When the two diagonals of ABCD are equal, since the sides of PQRS are half of them.*
