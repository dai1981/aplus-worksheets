## Why your 256 GB phone never shows 256

Buy a handphone with 256 GB, open the settings, and some systems report about 238. Nobody has cheated you. The box counts in thousands and the software counts in 1024s.

The SEC syllabus gives each way of counting its own name, and you are expected to use the right one.

| Decimal prefix | Binary prefix |
| 1 kB = 1000 bytes | 1 KiB = 1024 bytes |
| 1 MB = 1000 kB | 1 MiB = 1024 KiB |
| 1 GB = 1000 MB | 1 GiB = 1024 MiB |
| 1 TB = 1000 GB | 1 TiB = 1024 GiB |
| 1 PB = 1000 TB | 1 PiB = 1024 TiB |

Look for the small **i**. It stands for *binary*. With an i you multiply by 1024, without it by 1000. The questions above say which size they use, so read the bracket at the end of each one.

::: Two sizes of three
? How many bytes are in 3 KiB, and how many in 3 kB?
3 × 1024 = 3072
3 × 1000 = 3000
= 3 KiB is 72 bytes more than 3 kB.
:::

The gap grows with the size. A kibibyte is 2.4% bigger than a kilobyte, but a gibibyte is about 7.4% bigger than a gigabyte. That is where your 18 "missing" units went.

## Bits or bytes?

A small **b** is a bit and a big **B** is a byte, which is 8 bits. Internet plans are sold in bits: a line of 1 Gbps moves 1000 million *bits* each second, or 125 MB. Files are measured in bytes. Divide by 8 to go from bits to bytes, multiply by 8 to go back.

## Denary to binary, by taking away

Write the place values once, then ask the same question eight times: *does it still fit?*

::: Write 77 in binary
? 128 64 32 16 8 4 2 1
128 does not fit: 0
64 fits, 13 left: 1
32 and 16 do not fit: 0 0
8 fits, 5 left: 1
4 fits, 1 left: 1
2 does not fit, 1 fits: 0 1
= 01001101
:::

!bits 01001101 | 64 + 8 + 4 + 1 = 77

Two quick checks: an odd number must end in 1, and the largest number in 8 bits is 255.

## Hex is binary in groups of four

Four bits make 16 patterns, and one hex digit has 16 symbols: 0 to 9 and then A to F. So the two fit together perfectly, and you can change between them without any large sum.

| Hex | Denary | Binary |
| 9 | 9 | 1001 |
| A | 10 | 1010 |
| B | 11 | 1011 |
| C | 12 | 1100 |
| D | 13 | 1101 |
| E | 14 | 1110 |
| F | 15 | 1111 |

Cut from the **right**. If the group on the left is too short, fill it with zeros in front: 110101 becomes 0011 0101, which is 35 in hex.

::: From hex 4D to denary
? The left digit counts sixteens.
4 × 16 = 64
D = 13
64 + 13 = 77
= 77, the same number as above
:::

Going the other way, divide by 16. For 200: 16 goes into 200 twelve times with 8 left, and 12 is C, so 200 is C8.

## Python can mark your work

```py
print(bin(77), hex(200))
print(int("01001101", 2), int("4D", 16))
print(3 * 1024 - 3 * 1000)
---
0b1001101 0xc8
77 77
72
```

The letters `0b` and `0x` only tell you which base follows. Python leaves out the zero in front, so add it yourself when a question asks for 8 bits.

## Where marks are lost

- "10 in hex is ten." It is sixteen. <!--wrong-->
- Cutting 110101 from the left into 1101 and 01. <!--wrong-->
- Writing 12 as a hex digit instead of C.
- Multiplying by 1000 although the unit says MiB.

## Five minutes at home

1. Look up the free space of your handphone. Write it in MB and in bits.
2. A colour on a web page is written as six hex digits, such as #EE2536, a red. Turn the first two digits into denary. (EE = 14 × 16 + 14 = 238)
3. Take today’s date, for example 25, and write it in binary and in hex: 00011001 and 19.
