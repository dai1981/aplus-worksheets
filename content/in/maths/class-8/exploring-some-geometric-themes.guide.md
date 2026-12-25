## A temple made of temples

Look at the tower of the Kandariya Mahadeva temple in Khajuraho, built about a thousand years ago. Around the great tower lean smaller towers of the same form, and on these there are smaller ones again. Fern leaves do it too, and so does cauliflower: break off a piece, and it looks like a whole little cauliflower.

Shapes that contain themselves are called **fractals**. The builders of Khajuraho knew no such word, but they had the idea. You need only **one rule**, repeated again and again.

## One rule, many triangles

Take a triangle, join the midpoints of its sides and remove the middle piece. Do the same with every triangle that is left.

!draw 320 130 ; p G 60,20 100,90 20,90 ; p G 160,20 200,90 120,90 ; p W 140,55 180,55 160,90 ; p G 260,20 300,90 220,90 ; p W 240,55 280,55 260,90 ; p W 250,37 270,37 260,55 ; p W 230,72 250,72 240,90 ; p W 270,72 290,72 280,90 ; t 60 112 "1" 14 K ; t 160 112 "3" 14 K ; t 260 112 "9" 14 K | Steps 0, 1 and 2 of the Sierpinski triangle

| Step | Triangles | Area that is left |
| 0 | 1 | 1 |
| 1 | 3 | {3/4} |
| 2 | 9 | {9/16} |
| 3 | 27 | {27/64} |
| n | 3^n | (3 out of 4)^n |

More and more triangles, less and less area. After 10 steps there are 59,049 triangles, but only about 5.6% of the area.

The **Koch snowflake** does something else. Every side becomes four sides, each a third as long. So the length grows by the factor {4/3} each time.

::: The coast of the snowflake
? The triangle at the start has a perimeter of 27 cm. How long is it after 3 steps?
27 × 4 ÷ 3 = 36
36 × 4 ÷ 3 = 48
48 × 4 ÷ 3
= 64 cm
:::

If you go on, the line becomes longer than any road you can name. And yet the snowflake fits on your page. Coastlines behave in the same way: the finer you measure, the longer they get.

## Three pictures of one thing

A carpenter needs no photo of a chair. He needs it from the **front**, from the **side** and from **above**. Each view leaves something out, all three together leave out hardly anything.

::: What does the front view show?
? A building of cubes has these heights, seen from above. Back row 1, 3, 2. Front row 2, 1, 1
From the front you see the tallest tower in each column
2, 3, 2
= 7 squares
:::

And the number of cubes? 1 + 3 + 2 + 2 + 1 + 1 = 10. So the front view hides three. Could you take cubes away without changing the front view? Yes: in the first column, for example, the back one stands hidden behind the front two.

On **isometric paper**, where the dots form triangles, you can draw the building so that three sides are visible at once. Heights stay upright, and the other edges run slantwise to the left and the right. All edges keep their true length, and that is why engineers like it.

## The ant on the box

An ant sits at one corner of a cube with edges of 10 cm and wants to go to the corner that lies farthest away. Ants cannot fly, so it has to walk on the faces.

| Path | Length |
| along three edges | 30 cm |
| one edge, then a face diagonal | about 24.1 cm |
| straight over two faces | about 22.4 cm |

How do you find the last one? **Unfold** two faces that share an edge. Now they form a flat rectangle of 10 by 20, and in the plane the shortest way is a straight line.

::: The straight way
? Length in a rectangle of 10 by 20
100 + 400 = 500
√500
= about 22.4 cm
:::

In a box with three different edges it is worth taking care, since there are several ways to unfold it. For 3, 4 and 5 cm you can get √74, √80 or √90. The shortest is √74: put the **two shorter** edges together, 3 + 4 = 7, and keep the 5 by itself.

## Tins and balls

Not every solid opens so easily. A cylinder does: a tin becomes two circles and a rectangle that is as long as the edge of the circle. An ant that climbs round the tin walks a straight line on the label. Peel off the label and see. A ball, on the other hand, can never be laid flat. That is why every map of the world cheats somewhere.

## Your own fractal rangoli

Draw a large square with chalk or on paper. On the middle of each side draw a square half as large, pointing outward. On each of its free sides do it again. How many squares are there after step 1, step 2 and step 3? At which step does your hand give up? Write down the rule for the number, and let someone else continue your table without seeing the picture.
