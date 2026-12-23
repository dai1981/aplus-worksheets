## Adding with only two digits

It works like adding in grade 2. Only the carry comes sooner: not at ten, but at **two**.

| Sum | Write | Carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

In words: two ones make a 10 (that is 2), three ones make an 11 (that is 3).

!cells carry: _ 1! 1! _ _ / 22: 1 0 1 1 0 / +_7: _ _ 1 1 1 / =_29: 1* 1* 1* 0* 1* noidx | From right to left. The top row shows the carries.

::: Check it in decimal
? Is 10110 + 111 = 11101 right?<!--wrong-->
10110 is 16 + 4 + 2 = 22. 111 is 7. 11101 is 16 + 8 + 4 + 1 = 29.
22 + 7 = 29
= Yes. This check takes ten seconds. Do it every time.
:::

::: A long chain of carries
? 01111111 + 1
Every column: 1 + 1 (the carry) → write 0, carry 1.
= 10000000. In decimal: 127 + 1 = 128. It is like 999 + 1 = 1,000.
:::

## When the box is too small: overflow

One byte has 8 bits. The largest number is 11111111 = 255.<!--wrong-->

::: 200 + 100 in one byte
? 11001000 + 01100100
The result is 1 00101100: that is **nine** bits.
The byte keeps only the last eight: 00101100, which is 44.
= 44 instead of 300. This is an **overflow error**.
:::

An old mileage counter does the same: after 99,999 comes 00,000. In 1996 the rocket Ariane 5 broke apart about 40 seconds after launch, because a number was too large for its 16 bits.

*How do you see it?* A carry comes out at the left end. Or in decimal: the sum is over 255.

## Why hexadecimal?

1101001110100110 – can you copy that without a mistake? People cannot. So we group **four bits** into one sign. Four bits have 16 patterns, but we have only ten digits. So we borrow six letters.

| Decimal | Bits | Hex | | Decimal | Bits | Hex |
| 0 | 0000 | 0 | | 8 | 1000 | 8 |
| 1 | 0001 | 1 | | 9 | 1001 | 9 |
| 2 | 0010 | 2 | | 10 | 1010 | A |
| 3 | 0011 | 3 | | 11 | 1011 | B |
| 4 | 0100 | 4 | | 12 | 1100 | C |
| 5 | 0101 | 5 | | 13 | 1101 | D |
| 6 | 0110 | 6 | | 14 | 1110 | E |
| 7 | 0111 | 7 | | 15 | 1111 | F |

The long number from above is now D3A6. Learn three by heart, **A = 10, C = 12, F = 15**, and count from there.<!--wrong-->

## Three ways through the triangle

### Binary ↔ hex: cut into groups of four

Start on the **right**. Fill up with zeros on the left if you must.

::: Both directions
? (a) 101101 to hex (b) 7E to binary
(a) 10 | 1101 → 0010 | 1101 → 2 and D
(b) 7 → 0111, E → 1110
= (a) 2D (b) 01111110
:::

### Hex → decimal: the left digit is worth 16

::: What is B4?
? B is 11.
11 × 16 = 176
176 + 4 = 180
= 180
:::

### Decimal → hex: divide by 16

::: What is 214 in hex?
? How many 16s fit in, and what is left over?
13 × 16 = 208
214 − 208 = 6
13 is D.
= D6
:::

Python knows it, too:

```py
print(hex(214), bin(214))
print(int("B4", 16), int("10110", 2))
---
0xd6 0b11010110
180 22
```

The *0x* and *0b* in front only say which number system it is.

## Where you meet hex

- **Colors on web pages:** #FF8000 means red FF (255), green 80 (128), blue 00 (0): orange.
- **MAC addresses** of network cards: 3C-52-82-1F-A0-07
- Error codes and the insides of files

::: Guess the color
? #00FF00, #FFFFFF, #777777, #FFFF00
All three the same: a gray (or black, or white).
= green, white, gray, yellow (red and green light together)
:::

**Not true:** "Computers work in hex, because it is shorter." The computer stores the very same bits. Hex is only *for people*.

::: Is it a trap?
? How much is 10 in hexadecimal?
One 16 and no ones.
= 16. And 10 in binary is 2. That is why we often write a small base: 10₁₆, 10₂.
:::

**Riddles:** (1) What comes after 9F? (2) Which is larger, 1F or 30 (both hex)? (3) Which words can you write with A to F and 0 for O? *BEEF, C0FFEE, FACADE …* *(1: A0. 2: 30, that is 48, and 1F is only 31.)*
