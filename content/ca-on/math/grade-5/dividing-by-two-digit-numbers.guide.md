## Make a helper list

Dividing by 32 feels hard because nobody knows the 32 times table. So write a small piece of it yourself.

| 32 × 1 | 32 × 2 | 32 × 5 | 32 × 10 | 32 × 20 |
| 32 | 64 | 160 | 320 | 640 |

You only need doubles, ten times, and half of ten times. With these five numbers you can do nearly every division by 32.

::: 672 ÷ 32
? How many 32s fit into 672?
20 × 32 = 640. Left: 32
1 × 32 = 32. Left: 0
20 + 1
= 21
:::

!area 20 1 x 32 | The area is 672. One side is 32. The other side grows piece by piece.

## How many digits will the answer have?

Before you start: 10 × 32 = 320 and 100 × 32 = 3200. 672 lies between them, so the answer has *two* digits. And 288 ÷ 36? 10 × 36 = 360 is already too much. One digit.

## The algorithm is the same thing, written shorter

::: 782 ÷ 23
? How many 23s are in 78 tens?
3, because 3 × 23 = 69. (This 3 means 30, and 30 × 23 = 690.)
78 − 69 = 9 tens left. Bring down the 2: 92.
How many 23s are in 92? 4 × 23 = 92.
= 34
:::

"Bring down" means: 9 tens and 2 ones are 92 ones. Nothing falls from the sky.

## The first guess is allowed to be wrong

178 ÷ 28. Round 28 to 30. Six 30s are 180, hmm, too much. Try 5? 5 × 28 = 140, 38 left. But 38 is more than 28! So one more fits: 6 × 28 = 168, 10 left.

- What's left is *negative*? Your guess was too big.
- What's left is *as big as the divisor or bigger*? Too small.
- Otherwise: just right.

Use a pencil and an eraser. Everybody guesses.

## What does the remainder want?

::: Buses to Science North
? 212 students and teachers travel to Sudbury. One bus has 48 seats. How many buses?
4 × 48 = 192, 20 people left
= 5 buses
:::

::: Maple syrup
? 250 bottles are packed 12 in a box. How many boxes are full?
20 × 12 = 240, 10 bottles left
= 20 full boxes
:::

::: Rope
? 150 m of rope is cut into 12 equal pieces. How long is each piece?
12 × 12 = 144, 6 m left. {6/12} is a half.
= 12{1/2} m
:::

Round up, leave out, or share the rest: your *story* chooses.

## Cut both numbers in half

360 ÷ 24 is the same as 180 ÷ 12, and that's the same as 90 ÷ 6: 15. If twice as many cookies are shared by twice as many people, everybody gets just as much. Careful: with a remainder, this trick changes the remainder.

## Always go back

34 × 23 = 782. Multiply and add the remainder. If you land on the number you started with, you can close the book.

## Target 25

Roll a number cube five times and write down the digits. Build ☐☐☐ ÷ ☐☐ so that the answer comes as close to 25 as possible. After a few rounds you'll estimate before you write.

## For grown-ups in Ontario

B2.7 is limited to three-digit numbers divided by two-digit numbers. As with multiplication, the area model and the algorithm should be *connected*. If your child writes a helper list or subtracts 10 × 32 twice instead of 20 × 32 at once, that's fine. The thinking is the same, and it can be shortened later.
