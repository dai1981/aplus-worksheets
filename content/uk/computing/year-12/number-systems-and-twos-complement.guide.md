## The milometer trick

Turn an old car’s milometer back from 00000 by one: it shows 99999. So 99999 behaves like −1: add 1, and you have 00000. **Two’s complement is nothing else, in binary.** 11111111 is one *before* nought.

!draw 440 230 ; o 220 115 90 W+K ; t 220 18 "0" 15 ; t 328 48 "00000001 = 1" 12 ; t 328 118 "2" 14 ; t 220 224 "127, then −128" 14 ; t 108 48 "11111111 = −1" 12 ; t 110 118 "−2" 14 ; - 220,26 220,40 K 3 ; - 220,190 220,206 R 5 ; t 220 108 "clockwise: + 1" 13 ; t 220 128 "anticlockwise: − 1" 13 | At the bottom there is the seam: 127 + 1 jumps to −128. That is an overflow.

## Why the first bit counts as negative

| −128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |

::: Value
−128 + 32 + 16 + 4 = −76
= −76
:::

::: At a glance
? Positive or negative, odd or even? a) 10000001 b) 01010110
−128 + 1 = −127
= a) negative, odd (−127) b) positive, even (86)
:::

## Two ways to negate

**Flip all, add 1.** 76: 01001100 → 10110011 → 10110100.

**From the right:** copy up to and including the first 1, flip the rest. 01001**100** → 10110**100**.

::: Prove that "flip and add 1" works
? What do you get if you add a number and its flipped version?
n + flipped = 11111111, that is −1 (every column has exactly one 1)
so flipped = −1 − n, and flipped + 1 = −n
= Done. It is true for *any* length
:::

::: −40 in 8 bits?
40: 00101000. From the right: …1000 stays, the rest is flipped.
= 11011000. Check: −128 + 64 + 16 + 8 = −40
:::

## Sign and magnitude: why it lost

There the first bit means only "minus". 10000101 would be −5.

::: Two disadvantages
? Add 5 and −5 in both ways.
Sign and magnitude: 00000101 + 10000101 → 10001010, that would be −10
Two’s complement: 00000101 + 11111011 → (1)00000000
= Ordinary adding doesn’t work, so extra circuits are needed. And there are *two* noughts, +0 and −0
:::

## Subtracting = adding

::: 58 − 73
58: 00111010
−73: 10110111
```text
   00111010
 + 10110111
   11110001
```
−128 + 64 + 32 + 16 + 1 = −15
= −15
:::

One circuit does both. That’s the entire point.

**The ninth bit:** with two’s complement a carry out at the front is simply *dropped*. That is no error!

::: Then what *is* an overflow here?
? 100 + 60 with 8 bits
01100100 + 00111100 → 10100000: −96!
= If two **positive** numbers give a negative, or two negatives a positive. With one of each it can never happen. Why not? Because the result lies between them
:::

## Range

| Bits | From | To |
| 4 | −8 | 7 |
| 8 | −128 | 127 |
| 16 | −32,768 | 32,767 |

::: Why one more below than above?
= Of the 256 patterns 128 begin with 1: −128 to −1. The other 128 begin with 0, and one of them is the nought itself
:::

In 2014 the counter below a music video on YouTube was close to 2,147,483,647, the highest value with 32 bits in two’s complement. The site changed over to 64 bits in time.

## Hexadecimal with a sign

::: What is FE as an 8-bit number in two’s complement?
11111110: −128 + 126 = −2
= −2. A hint: first hex digit 8 or more → negative
:::

::: More bits needed: sign extension
? Turn 1011 (−5) and 0101 (5) into 8 bits.
= 11111011 and 00000101. You repeat the *first* bit. 00001011 would be 11, not −5
:::

## Mixed practice without a table

::: Five in five minutes
? a) 11110110 in denary b) −100 in binary c) 01111111 + 00000001 d) 25 − 30 e) smallest number in 6 bits
a) −128 + 118 = −10
b) 100: 01100100 → 10011100
c) 10000000: −128, overflow
d) 00011001 + 11100010 → 11111011: −5
= a) −10 b) 10011100 c) −128 (overflow) d) −5 e) −32
:::
