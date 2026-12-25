## A colour with six signs

Web designers often write the green of the Irish flag as `#169B62`. That is not a word and not an ordinary number. It is three bytes, for red, green and blue, in **hexadecimal**.

| | Red | Green | Blue |
| in hex | 16 | 9B | 62 |
| in decimal | 22 | 155 | 98 |

How do you get from one line to the other, and why do people not simply write the decimal numbers? That is what this page is about.

## Three ways of writing the same amount

Take twenty-nine sheep. The sheep do not change when you count them differently.

| System | Signs | Place values | 29 looks like |
| decimal | 0–9 | 100, 10, 1 | 29 |
| binary | 0, 1 | 128, 64, 32, 16, 8, 4, 2, 1 | 00011101 |
| hexadecimal | 0–9, A–F | 16, 1 | 1D |

In hex a single sign has to go up to fifteen, so the letters help out: A is 10, B 11, C 12, D 13, E 14, F 15.

## Decimal to binary: pay with coins

Imagine coins worth 128, 64, 32, 16, 8, 4, 2 and 1, *one of each*. Begin with the largest that fits.

::: Pay 77
? Which coins?
128 is too much: 0
64 fits: 1, and 13 are left
32 no: 0. 16 no: 0
8 fits: 1, and 5 are left
4 fits: 1, and 1 is left
2 no: 0. 1 fits: 1
= 01001101
:::

!bits 01001101 | 64 + 8 + 4 + 1 = 77

The other way round you only add up the coins that carry a 1. A look at the last bit tells you at once whether the number is odd.

## Binary and hex: cut in the middle

This is why programmers like hex. **Four bits are always exactly one hex sign.** You cut the byte in two halves (each is called a *nibble*) and translate each on its own.

!cells noidx byte: 1 1 0 1 1 0 1 0 / values: 8~ 4~ 2~ 1~ 8~ 4~ 2~ 1~ | Left half: 8 + 4 + 1 = 13, that is D. Right half: 8 + 2 = 10, that is A. So the byte is DA.

Note that in *each* half the values are 8, 4, 2, 1. For the left half people often want to use 128, 64, 32, 16, and then nothing fits.

With decimal you cannot cut like this. The whole byte 11011010 is 218, and no part of 218 tells you anything about the left four bits.

## Hex and decimal

The left sign counts sixteens, the right one counts ones.

- 9B is 9 × 16 + 11 = 155.
- Back again: 155 ÷ 16 goes 9 times, and 11 is left. 9 and B.

The largest is FF: 15 × 16 + 15 = 255, the same limit as in eight bits. And the number written 10 in hex is **sixteen**, not ten.

Where else do you meet it? In MAC addresses, in error codes, in the inside of files. Computers do not use hex. They work in binary. Hex is for *people*, because 8 signs are easier to copy without a mistake than 32.

## The ladder of units

bit → nibble (4 bits) → byte (8 bits) → kilobyte → megabyte → gigabyte → terabyte → petabyte

From the byte upwards each step is 1,000. (In some books it is 1,024. Those units have the proper names *kibibyte* and *mebibyte*. Follow what the question says.)

::: Two steps at once
? How many bits are 2 megabytes?
2 MB = 2,000 kB = 2,000,000 bytes
2,000,000 × 8 = 16,000,000
= 16 million bits
:::

If you go to a **smaller** unit, the number must become **larger**. If your answer went the other way, you divided where you should have multiplied.

## Ask Python

```py
print(bin(77), hex(155))
print(int("11011010", 2), int("9B", 16))
---
0b1001101 0x9b
218 155
```

The prefixes `0b` and `0x` only show which system it is. Python leaves out zeros at the front, so put them back when a full byte is wanted.

## Look for your colour

Open any drawing program, choose a colour and look for the box with the `#`. Try `#FF0000`, then `#800000`, then `#000000`. What does the first pair do? Then find the code for the colour of your county jersey.

## Check yourself

1. Write 45 in binary with eight bits.
2. Write 00111110 in hex.
3. How much is the hex number A5 in decimal?

*Answers: 1. 00101101. 2. 3E. 3. 165.*
