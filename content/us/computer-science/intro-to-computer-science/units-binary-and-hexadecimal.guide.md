## Why just two digits?

A wire with ten different voltages would be possible. But then heat or a bad contact turns a 6 into a 7, and nobody notices. With only two states, *current* and *no current*, a small disturbance does no harm. **Binary is not clever, it is robust.**

## Units: a ladder with two kinds of steps

!flow 1 nibble: 4 bits ; 1 byte: 8 bits ; 1 KB: 1,000 bytes ; 1 MB: 1,000 KB | Between bits and bytes it is always 8. From the byte upward it is always 1,000: KB, MB, GB, TB, PB.

- From **large to small**: multiply. 3 GB = 3,000 MB
- From **small to large**: divide. 4,500 KB = 4.5 MB

::: Two steps
? How many bits are in 5 KB?
5 × 1,000 = 5,000 bytes
5,000 × 8 = 40,000
= 40,000 bits
:::

::: Mb and MB
? Your internet has 100 Mb/s (mega**bits**). How long does a game of 50 GB (giga**bytes**) take?
100 Mb ÷ 8 = 12.5 MB per second
50 GB = 50,000 MB
50,000 ÷ 12.5 = 4,000 s
= 4,000 seconds, more than an hour. Advertising always uses the larger number!
:::

*1,000 or 1,024?* In this course a kilobyte has 1,000 bytes. Windows calculates with 1,024. That is why a new "1 TB" disk shows only 931 GB there. Nobody has stolen anything.

## Decimal → binary: two methods

**Method 1: subtract.** Take the largest place value that fits, again and again.

::: 106
? 128 64 32 16 8 4 2 1
106 − 64 = 42
42 − 32 = 10
10 − 8 = 2
2 − 2 = 0
Used: 64, 32, 8, 2
= 01101010
:::

**Method 2: divide by 2** and note the remainders. Read them from the *bottom* up.

| 106 | ÷ 2 | remainder |
| 106 | 53 | 0 |
| 53 | 26 | 1 |
| 26 | 13 | 0 |
| 13 | 6 | 1 |
| 6 | 3 | 0 |
| 3 | 1 | 1 |
| 1 | 0 | 1 |

From the bottom: 1101010. Method 2 also works for very large numbers and in a program:

```py
n = 106
bits = ""
while n > 0:
    bits = str(n % 2) + bits
    n = n // 2
print(bits)
---
1101010
```

## Quick checks

- The last bit is 1 → the number is **odd**.
- All eight are 1 → 255. Exactly one 0 → 255 minus this place value. *11101111 is 255 − 16 = 239.*<!--wrong-->
- With n bits: 2^n patterns, and the largest number is 2^n − 1.

::: The other way around
? You want to number 500 lockers. How many bits do you need?
2^8 = 256 is too few, 2^9 = 512 is enough.
= 9 bits
:::

## Hexadecimal: the shortcut

One hex digit = one nibble. So never go through decimal if you do not have to.

!cells binary: 1101 1011 / hex: D* B* noidx | 11011011 = DB. Each group of four is translated by itself.

| Way | How |
| binary → hex | groups of 4 from the right |
| hex → binary | each digit becomes 4 bits, **with zeros in front** |
| hex → decimal | first × 16 + second |
| decimal → hex | ÷ 16: quotient and remainder |

::: Do not forget the zeros
? 5E in binary?
5 → 0101 (not 101!), E → 1110
= 01011110
:::

::: And 3 digits
? What is 2A7 in decimal? The places are 256, 16, 1.
2 × 256 = 512
10 × 16 = 160
512 + 160 + 7 = 679
= 679
:::

## Colors: a use from everyday life

#1DB954 is a certain green. Red 1D = 29, green B9 = 185, blue 54 = 84. Each part goes from 00 to FF, that is, from 0 to 255.<!--wrong-->

::: Make it darker
? The color #80C040 should have only half the brightness. What is the code?
Halve each part: 80 (128) → 40 (64). C0 (192) → 60 (96). 40 (64) → 20 (32).
= #406020
:::

How many colors are there? 256 × 256 × 256 = 16,777,216.

## Which one is larger?

Before comparing, put everything into *one* system.

::: Sort them
? 1F (hex), 11110 (binary), 32 (decimal)
1F = 16 + 15, that is 31. 11110 = 16 + 8 + 4 + 2, that is 30.<!--wrong-->
= 11110, 1F, 32
:::

**Clock in binary:** draw a clock with 5 lamps for the hours (16 8 4 2 1) and 6 for the minutes (32 16 8 4 2 1). Which lamps are on at 9:45 p.m.? *(21: 10101; 45: 101101.)* At which time are all of the hour lamps on? Think about it for a moment! *(Never: that would be 31 o'clock.)*
