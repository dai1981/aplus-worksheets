## Counting with two fingers

We have ten fingers, and so we have ten digits: 0 to 9. A computer has only **switches**. A switch is off or on: **0** or **1**. One such digit is a **bit**. How can you count with only two digits?

Think of cards with dots. Each card has twice as many as the one to its right.

!cells 16 8 4 2 1 noidx | Card up = 1, card down = 0

- 5 = one 4 and one 1 → 00101
- 6 = one 4 and one 2 → 00110

::: Why does each card double?
? You have the cards 1, 2, and 4. Which numbers can you make? What is the next one that you cannot make?
1, 2, 3 (2 + 1), 4, 5, 6, 7 (4 + 2 + 1). All of them!
= 8 is missing. So the next card must be 8.
:::

## Read a binary number

!bits 10110 | Green means: this card is up.

1. Write the place values above it, **starting on the right**: 1, 2, 4, 8, 16.
2. Add the ones that have a 1 below them.

::: Read 01101
? Which number is it?
Place values: 16 8 4 2 1. A 1 is under 8, 4, and 1.
8 + 4 + 1 = 13
= 13
:::

It is the same with our own numbers! In 352 the places are worth 100, 10, 1. Each one is *ten* times the next one. In binary it is *two* times.

## Write a number in binary

Start with the **largest** card that fits. Take it away. Go on with the rest.

::: Write 21 with 5 bits
? 16 8 4 2 1
16 fits into 21: write 1, 21 − 16 = 5 left.
8 does not fit into 5: write 0.
4 fits: write 1, 5 − 4 = 1 left.
2 does not fit: write 0. 1 fits: write 1.
= 10101. Check: 16 + 4 + 1 = 21.
:::

**Do not forget the zeros!** 10101 and 111 are not the same. A zero says, "This card is down," just like the 0 in 502.

## Count up and see the pattern

| Number | 4 | 2 | 1 |
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 |
| 7 | 1 | 1 | 1 |

The right column changes each time: 0, 1, 0, 1. The middle one changes every two rows and the left one every four rows.

**A quick check:** if the last bit is 1, the number is *odd*. Why? Only the last card is odd.

## How many are possible?

One bit: 2 possibilities. Each more bit **doubles** them, because each old pattern can now have a 0 or a 1 in front.

| Bits | Patterns | Largest number |
| 1 | 2 | 1 |
| 2 | 4 | 3 |
| 3 | 8 | 7 |
| 4 | 16 | 15 |
| 5 | 32 | 31 |
| 8 | 256 | 255 |

::: Why is the largest number one less?
? With 4 bits there are 16 patterns. Why is the largest number not 16?
= The first pattern, 0000, is the number 0. So they go from 0 to 15.
:::

::: How many bits?
? You want to give each of the 26 letters its own pattern. How many bits do you need?
4 bits: 16, too few. 5 bits: 32, enough.
= 5 bits, and 6 patterns are left over
:::

## Everything is bits

Eight bits are a **byte**. In one byte you can store one letter. The computer agrees on a list: A is 65, that is 01000001. A picture is a list of colors, a song a list of heights of the sound wave, and each one is a number in binary.

## Why not simply ten kinds of voltage?

It has been tried. But a wire that should be "7" is easily mistaken for "6" or "8" when it gets warm. "On" and "off" are easy to keep apart. *Simple is safe.*

## Magic trick

Make five cards. Card 1 has all numbers from 1 to 31 with a 1 at the *ones* place (1, 3, 5, …). Card 2 has all with a 1 at the *twos* place (2, 3, 6, 7, …), and so on. Somebody thinks of a number and tells you on which cards it stands. You add the *first* numbers of these cards, and there it is! Can you explain why it works?
