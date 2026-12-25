## Why your download is “eight times too slow”

The family signs up for internet at “200 megabits a second”. A game of 50 gigabytes should be there in four minutes, right? It takes more than half an hour. Nobody cheated. The plan counts **bits** (Mb), and the file counts **bytes** (MB).

::: How long does it really take?
? 50 GB at 200 Mb a second
200 Mb ÷ 8 = 25 MB each second
50 GB = 50000 MB
50000 ÷ 25 = 2000 seconds
= About 33 minutes
:::

A small b is a bit. A capital B is a byte. That one letter is a factor of 8.

## The ladder of units

| Unit | Is | About as much as |
| bit | 0 or 1 | the answer to a yes or no question |
| nibble | 4 bits | one hexadecimal digit |
| byte | 8 bits | one letter |
| kilobyte, KB | 1000 bytes | a short paragraph |
| megabyte, MB | 1000 KB | a small photo |
| gigabyte, GB | 1000 MB | an hour of video at low quality |
| terabyte, TB | 1000 GB | a few hundred movies |

Up the ladder you **divide** by 1000, down the ladder you multiply. Only the step between bits and bytes uses 8.

## Binary: which weights are on the scale?

Think of an old balance with the weights 128, 64, 32, 16, 8, 4, 2 and 1, and only one of each. To write 77, start with the largest weight that isn’t too heavy.

!bits 01001101 | 64 + 8 + 4 + 1 = 77

::: 77 in binary
? Which weights do you need?
77 − 64 = 13
13 − 8 = 5
5 − 4 = 1
1 − 1 = 0
= 64, 8, 4 and 1: 01001101
:::

Two quick checks: an odd number ends in 1, and a number from 128 up starts with 1 when it has 8 bits.

## Hexadecimal: binary with better handwriting

Nobody likes to copy 1010110000111110. Cut it into fours and give each group one symbol:

| Bits | Hex | Decimal |
| 1010 | A | 10 |
| 1100 | C | 12 |
| 0011 | 3 | 3 |
| 1110 | E | 14 |

So it is AC3E. The computer still stores binary. Hexadecimal is for **people**.

::: 2F in decimal
? The left digit counts sixteens, the right digit counts ones
2 × 16 = 32
F = 15
32 + 15
= 47
:::

Let Python check your homework, after you’ve done it:

```py
print(0b01001101)
print(0x2F)
print(bin(77), hex(77))
---
77
47
0b1001101 0x4d
```

The start 0b or 0x tells you which system it is. Without it, “10” could be two, ten or sixteen.

## Where you meet it

- **Colours on a web page.** #FF7A00 is a strong orange: red FF (255), green 7A (122), blue 00.
- **The address of a network card**, such as 3C:52:82:0A:9F:11. Twelve hex digits are 48 bits.
- **Error codes** on a blue screen.

## Make it your own

1. Write the day and the month of your birthday in binary. December needs only four bits. Why?
2. Mix a colour for your school team as a hex code. Which pair do you change to make it darker?
3. How high can you count on the fingers of one hand if every finger is a bit? (More than 5. It’s 31.)
