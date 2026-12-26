## The secret of the switch

A motor is on or off. A lamp is lit or it is not. A touch sensor is pressed or not. A robot is full of things that know just two states, and we write them as **1** and **0**. One such digit is a **bit**.

With *one* bit you can say little. With two there are four messages: 00, 01, 10, 11. Each further bit **doubles** the number.

::: How many?
? How many different patterns do four switches make?
2 × 2 × 2 × 2
= 16
:::

## Money that only exists in doubles

Imagine a country with notes of 1, 2, 4, 8, 16, 32, 64 and 128 rand. You have exactly **one** of each. A 1 means: *I put this note on the counter.* A 0: *it stays in my pocket.*

!bits 00010110 | 16 + 4 + 2 = 22

::: Read it
? What is 1011?
8 + 0 + 2 + 1
= 11, and *not* one thousand and eleven
:::

## The way back

You want to pay 45. Always lay down the largest note that fits.

- 64? Too much: 0
- 32? Fits, 13 left: 1
- 16? Too much: 0
- 8? Fits, 5 left: 1
- 4? Fits, 1 left: 1
- 2? Too much: 0
- 1? Fits: 1

So 45 = 101101.

::: Your turn
? 26
16 fits, 10 left; 8 fits, 2 left; 4 no; 2 fits; 1 no
= 11010
:::

## Two quick checks

1. Is the number odd? Then it ends in 1. Even: in 0.
2. Is it larger than 15? Then four digits are not enough.

::: Find the mistake without calculating
? Refilwe writes 37 = 100100.
37 is odd.
= The last digit must be 1. Correct is 100101.
:::

## What stands inside a byte

Eight bits together are a **byte**. The smallest is 00000000, that is 0, the largest 11111111, that is 255. If you count the zero, there are 256 of them. That is why colours on a screen go from 0 to 255, and why a motor in many robot programs is given a speed between 0 and 255.

::: Half throttle
? A motor accepts 0 to 255. Which number is roughly half speed?
= about 128, in binary 10000000: a single 1
:::

## Why not simply ten states?

One could build a wire with ten different voltages for 0 to 9. But a little disturbance, a warm day, a weak battery, and the 6 becomes a 7. On or off is so far apart that nobody confuses the two. Simple is reliable.

## Say it with four lamps

A robot is to show on four LEDs what it is doing. That gives 16 messages. Good engineers write down such a **code table**:

| LEDs | Message |
| 0000 | asleep |
| 0001 | battery low |
| 0010 | wall ahead |
| 0011 | battery low *and* wall ahead |

Look at the last row: it is made of the two above it. Here each lamp has its own meaning.

## Count to 31 on one hand

Thumb = 1, index finger = 2, middle finger = 4, ring finger = 8, little finger = 16. Up means 1. Count from 0 to 31 out loud, slowly. (At 4 put your hand quickly on the table.) When you can do it, play in pairs: one shows a hand, the other says the number. Then with both hands: up to 1 023. Who gets furthest in one break?
