## Addition with a column for the carry

!cells carry: _ _ 1! 1! 1! _ _ _ / 156: 1 0 0 1 1 1 0 0 / +_30: 0 0 0 1 1 1 1 0 / =_186: 1* 0* 1* 1* 1* 0* 1* 0* noidx | Write the carries above the next column, and you will not forget any.

The four cases: 0, 1, 10, 11. In the last one (1 + 1 + 1) many write only a 1 and forget the carry.

::: Check with decimal and with the last bit
? 10011100 + 00011110 = 10111010.<!--wrong-->
128 + 32 + 16 + 8 + 2 = 186, and 156 + 30 = 186.
Quick test: even + even must be even, so the last bit is 0.
= correct
:::

## Overflow: nine bits do not fit into eight

::: What happens?
? 01100100 (100) + 11101110 (238)
The full result is 1 01010010: 338.
In an 8-bit register only 01010010 is left.
338 − 256 = 82
= The computer thinks that 100 + 238 is 82. The CPU sets a *flag* (a warning bit), but the program has to look at it.<!--wrong-->
:::

**When is there an overflow?** Exactly when a carry comes out of the *leftmost* column. For one byte: when the sum is over 255.

Overflow has written history:

- In the arcade game *Pac-Man*, level 256 is half full of garbage, because the level number was stored in one byte.
- In 2014 the counter of the video "Gangnam Style" was changed on YouTube, because it was coming near 2,147,483,647: the largest number in 32 bits with a sign.
- On January 19, 2038, clocks that count the seconds since 1970 in 32 bits will overflow. People are already working on it.

## Shifts: multiply without multiplying

In decimal you put a 0 at the end, and the number is ten times as large: 37 → 370. In binary it is **two** times as large.

!cells 22: 0 0 0 1 0 1 1 0 / «_1: 0 0 1 0 1 1 0 0* / «_2: 0 1 0 1 1 0 0* 0* noidx | 22, then 44, then 88. On the right zeros come in.

| Shift | Effect | |
| left by 1, 2, 3, n | × 2, × 4, × 8, × 2^n | what falls out on the left is lost |
| right by 1, 2, 3, n | ÷ 2, ÷ 4, ÷ 8, ÷ 2^n | rounded **down** |

::: To the right
? 10000011 (131) three places to the right
The last three bits (011) fall out: 00010000
131 ÷ 8 = 16.375 → 16
= 16. The fallen bits were the remainder: 011 is 3, and 131 = 16 × 8 + 3.
:::

::: Too far to the left
? 01010000 (80) two places to the left, in 8 bits
1 01000000: a 1 falls out.
80 × 4 = 320, but 01000000 is 64
= 64 instead of 320. That is an overflow, too.
:::

In Python:

```py
print(22 << 2, 131 >> 3)
print(5 << 1 | 1)
print((80 << 2) & 255)
---
88 16
11
64
```

Python's numbers can grow without limit. The `& 255` keeps only the last eight bits, like a real register.

## Why does anybody want that?

A shift is only a set of wires: each bit goes one place further. It is about the simplest thing a CPU can do. Multiplying is more work. And so it splits up a multiplication into shifts and additions:

::: 13 × 10 with shifts
? 10 = 8 + 2
13 × 8 = 104 (shift by 3)
13 × 2 = 26 (shift by 1)
104 + 26 = 130
= 130. This is long multiplication as in grade 4, only in binary!
:::

## How does a circuit add?

- **Half adder:** two bits. Sum = A XOR B, carry = A AND B
- **Full adder:** two bits *and* the carry from the right

| A | B | Carry in | Sum | Carry out |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

Eight full adders in a row add two bytes. The *carry out* of one is the *carry in* of the next. And what comes out of the last one is the overflow.

## And subtraction? (for the curious)

A trick makes the adder do this as well. Turn all the bits around, add 1, and you have the *negative* number: **two's complement**.

::: 7 − 5 with an adder
? 5 is 00000101. Turned around 11111010, plus 1: 11111011
00000111 + 11111011 = 1 00000010<!--wrong-->
The ninth bit falls out.
= 00000010, that is 2
:::

**Magic trick:** ask a friend for a number from 1 to 31. Show five cards; on card *k* there are all numbers whose *k*-th bit is 1. Your friend says on which cards the number is. You add up the first number of each of these cards. Why does it always work? Make the cards and find out!
