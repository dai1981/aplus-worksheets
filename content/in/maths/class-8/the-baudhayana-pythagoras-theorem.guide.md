## An altar twice as large

In ancient India fire altars were built of bricks, and their size was laid down exactly. Sometimes a square altar was to be built again with **double the area**. How long must the new side be?

The first idea is to double the side. But then the area is four times as large. The next idea is one and a half times. That gives 2.25 times, still too large. The builders found the answer with a rope, and it is written in the *Shulba Sutra* of Baudhayana, from about 800 BCE. *Shulba* means cord.

!draw 300 180 ; p Y 150,20 220,90 150,160 80,90 ; p G 80,90 150,20 150,90 ; p H 150,20 220,90 150,90 ; p G 150,90 220,90 150,160 ; p H 80,90 150,90 150,160 ; p W 80,20 150,20 80,90 ; - 80,90 80,20 150,20 K 2 ; t 150 176 "slanted: 4 triangles, upright: 2" 12 K | The slanted square on the diagonal has twice the area

Stretch the cord along the **diagonal** of the small square, and use that as the new side. The small square holds two of the triangles, the slanted one holds four.

## From squares to rectangles

Baudhayana did not stop there. His next sutra says that the cord along the diagonal of an *oblong* makes the same area as its length and its breadth make separately. In our letters: **a² + b² = c²**.

This is the theorem that most countries name after Pythagoras, who lived about 300 years later. The NCERT book uses both names.

## Why it is always true

Take four copies of a right triangle with the short sides a and b and the long side c. Lay them into a large square with the side a + b, in two ways.

1. In the corners, turned round. In the middle remains one slanted square with the side c.
2. In pairs as two rectangles. There remain two upright squares, a² and b².

!draw 300 130 ; r 20 20 90 90 Y 0 ; p W 50,20 110,50 80,110 20,80 ; r 180 20 90 90 Y 0 ; r 180 20 30 30 W 0 ; r 210 50 60 60 W 0 ; - 210,50 270,20 K 2 ; - 180,110 210,50 K 2 ; t 65 70 "c²" 16 K ; t 195 40 "a²" 13 K ; t 240 86 "b²" 16 K | The four yellow triangles are the same on both sides

The large square is the same, and so are the four triangles. So what remains must be equal too: c² = a² + b². Cut it out of card, and you can **move** the proof with your fingers. It does not depend on a certain length, so it holds for every right triangle.

## Which side are you looking for?

The hypotenuse is opposite the right angle, and it is the longest side. Mark it first. Then there are only two cases.

::: The long side
? Legs 8 cm and 15 cm
64 + 225 = 289
√289
= 17 cm
:::

::: A leg
? A ladder of 6.5 m stands 2.5 m from the wall. How high does it reach?
The ladder is the hypotenuse, so subtract
42.25 − 6.25 = 36
= 6 m
:::

A quick check: the hypotenuse is longer than each leg, but shorter than both together. If you get 23 for legs of 8 and 15, you have added sides instead of squares.

In a square with the side a, the diagonal is a√2, about 1.414 times a. The Shulba Sutras give a remarkable value for it: 1 + {1/3} + {1/12} − {1/408}. Type it into a calculator. It is right to five places after the point.

## Three knots make a right angle

Mark a cord at 12 equal distances, and pull it tight into a triangle with the sides 3, 4 and 5. Opposite the 5 is a right angle. Masons still do this today to lay out a house, only with a tape and larger numbers such as 6, 8 and 10 feet.

This uses the theorem **backwards**: if 3² + 4² = 5², then the angle is right. Is 7, 9, 12 a right triangle? 49 + 81 = 130, but 12² = 144. No. The long side is too long, so the angle is more than 90°.

| Triple | Test |
| 3, 4, 5 | 9 + 16 = 25 |
| 5, 12, 13 | 25 + 144 = 169 |
| 7, 24, 25 | 49 + 576 = 625 |
| 8, 15, 17 | 64 + 225 = 289 |
| 12, 35, 37 | 144 + 1,225 = 1,369 |

All five are mentioned in the Shulba Sutras. If you multiply a triple by any number, you get another one: 6, 8, 10 or 30, 40, 50.

And here is a way to find new ones. Take an odd square and split it into two neighbours: 9² = 81 = 40 + 41. Then 9, 40, 41 is a triple. Why? The difference between two neighbouring squares, 41² − 40², is just 40 + 41.

## A question that waited 358 years

Squares can be split into two squares. Can a cube be split into two cubes? In 1637 the Frenchman Fermat wrote in a margin that it was impossible, for cubes and for every higher power, but that the margin was too narrow for his proof. Nobody found one until Andrew Wiles in 1994. He had read about the puzzle in a library when he was ten.

## Bhaskara’s broken bamboo

A bamboo 32 cubits high stands on level ground. The wind breaks it, and its tip touches the ground 16 cubits from the root. At what height did it break? This is from Bhaskara’s *Lilavati*. Call the height x. The broken part is 32 − x. Now you have a right triangle. Try to solve it, and check: the answer is 12. Can you invent the same problem with a coconut palm and other numbers, so that the answer is whole?
