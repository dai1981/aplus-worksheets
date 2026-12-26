## Eggs in boxes of eight

Count fifty eggs into boxes of ten: 5 boxes, 0 left over. We write 50. Count the same eggs into boxes of eight: 6 boxes, 2 over. Now we would write 62. The eggs have not become more. Only the size of the box has changed, and that is what **base** means: (50)₁₀ = (62)₈.

| System | Base | Digits |
| binary | 2 | 0, 1 |
| octal | 8 | 0 to 7 |
| decimal | 10 | 0 to 9 |
| hexadecimal | 16 | 0 to 9, then A = 10 up to F = 15 |

A digit is always smaller than the base. (185)₈ cannot exist, for in an egg box of eight there are never eight eggs left over.

## Any base into decimal: weights

Each place has a weight, namely a power of the base, beginning with 1 on the right.

::: The same method three times
? What are (1101)₂, (257)₈ and (2F)₁₆ in decimal?
8 + 4 + 0 + 1 = 13.
2 × 64 + 5 × 8 + 7 × 1 = 128 + 40 + 7 = 175.
2 × 16 + 15 × 1 = 47.
= 13, 175 and 47
:::

!bits 01011010 | 64 + 16 + 8 + 2 = 90

## Decimal into any base: divide and collect

Divide by the base again and again and note the remainders. Then read them **from the bottom upwards**.

| Divide | Quotient | Remainder |
| 482 ÷ 8 | 60 | 2 |
| 60 ÷ 8 | 7 | 4 |
| 7 ÷ 8 | 0 | 7 |

(482)₁₀ = (742)₈. Why from below? The first remainder is the single eggs, that is the last place. Read from above, it would be 247. Check with weights: 7 × 64 + 4 × 8 + 2 = 482.

For hexadecimal, remainders from 10 on become letters.

::: A remainder that becomes a letter
? Convert 749 to hexadecimal.
749 divided by 16 gives 46, remainder 13, that is D.
46 divided by 16 gives 2, remainder 14, that is E. The last remainder is 2.
= (2ED)₁₆
:::

## The short cut: 3 bits, 4 bits

8 is 2³ and 16 is 2⁴. So one octal digit stands for exactly three bits and one hexadecimal digit for exactly four. No calculation is needed, only grouping, **from the right**.

(10110111)₂

- In threes: 10 110 111 → 2 6 7 → (267)₈
- In fours: 1011 0111 → B 7 → (B7)₁₆

If you begin on the left, you get 101 101 11, and everything is wrong. If bits are missing on the left, fill up with zeros.

On the way back write each digit with its full number of bits. (5D)₁₆ is 0101 1101. The zero in front of 101 looks unnecessary, but one *inside* the number is vital: (205)₈ is 010 000 101, and whoever leaves out the three zeros has written a different number.

| Hex | Bits | Hex | Bits |
| 8 | 1000 | C | 1100 |
| 9 | 1001 | D | 1101 |
| A | 1010 | E | 1110 |
| B | 1011 | F | 1111 |

::: Octal into hexadecimal
? Convert (636)₈ to hexadecimal.
First into bits, three for each digit: 110 011 110.
Regroup from the right in fours: 1 1001 1110.
= (19E)₁₆
:::

There is no direct way from octal to hexadecimal; binary is the railway junction at which one changes trains.

## Numbers with a point

To the right of the point the weights are 1/2, 1/4, 1/8 …

(101.11)₂ = 4 + 1 + 0.5 + 0.25 = 5.75.

In the other direction the part after the point is **multiplied** by the base, and the whole parts are read from above. For 0.625: × 2 = 1.25 → 1; 0.25 × 2 = 0.5 → 0; 0.5 × 2 = 1.0 → 1. So 0.625 = (0.101)₂.

Try it with 0.1 and it never ends: 0.000110011… This is why Python prints 0.30000000000000004 for 0.1 + 0.2. It is not a fault of Python but of the box size.

## Let Python check

```py
print(bin(146), oct(352), hex(749))
print(int("10010010", 2))
print(int("636", 8), int("5D", 16))
---
0b10010010 0o540 0x2ed
146
414 93
```

The prefixes 0b, 0o and 0x show the base. In the examination you have to show the steps, but at home nobody forbids you to check.

## Where you see them

- The colour `#FF9933` on a web page: red 255, green 153, blue 51. Two hexadecimal digits for one byte.
- A MAC address such as `3C:5A:B4:…`: six bytes in hex.
- File permissions in Linux, `chmod 755`: octal, three bits for each group of people.

## A clock for the wall

Bend a paper strip with the numbers 1 to 12 for each of the three systems, binary, octal and hexadecimal, and paste them around an old clock. After a week you will read noon as 1100 or C without thinking. Then take the PIN code of your home town and write it in all four systems, once with division and once by way of the bits. Both ways must lead to the same station.
