## Two staircases

**Data**: bit → nibble (4 bits) → byte (8 bits) → KB → MB → GB → TB → PB. From the byte up each step is × 1,000.

**Place values**: 128, 64, 32, 16, 8, 4, 2, 1. Each one doubles.

::: A memory aid for the order
= **K**ind **M**others **G**ive **T**oast **P**romptly: kilo, mega, giga, tera, peta
:::

::: Which unit fits?
? a) one letter b) a photo from your phone c) a feature film in HD d) all the videos on a big platform
= a) 1 byte b) a few MB c) a few GB d) many PB
:::

::: In both directions
? a) 5 TB in GB b) 6,400 bits in bytes c) 0.25 GB in MB d) 12,000,000 bytes in MB
6,400 ÷ 8 = 800
= a) 5,000 b) 800 c) 250 d) 12
:::

## Denary → binary: two ways, take the one you like

**Way 1, take away.** 157: is 128 in it? Yes, 29 left. 64? No. 32? No. 16? Yes, 13 left. 8? Yes, 5. 4? Yes, 1. 2? No. 1? Yes.

!bits 10011101 | 157

**Way 2, keep halving.** Write down the remainders, and read them from *bottom to top*.

| | Half | Remainder |
| 157 | 78 | 1 |
| 78 | 39 | 0 |
| 39 | 19 | 1 |
| 19 | 9 | 1 |
| 9 | 4 | 1 |
| 4 | 2 | 0 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

::: Read upwards
= 10011101, the same
:::

::: Quick checks
? How can you tell at once that something is wrong?
= Odd number → must end in 1. Number from 128 on → must begin with 1. Number under 128 → begins with 0
:::

## Hex: always by way of nibbles

!flow denary ; binary ; nibbles ; hex | The safe way. There is a quicker one, but this one never lets you down.

::: 157 in hex
1001 | 1101
9 | 13
= 9D. Check: 9 × 16 + 13 = 157
:::

::: The quick way, for 201
201 ÷ 16 is 12, remainder 9
12 is C
= C9
:::

::: Mixed bag
? a) 3F in denary b) 01101010 in hex c) E4 in binary d) 100 in hex
3 × 16 + 15 = 63
0110 | 1010
1110 | 0100
100 ÷ 16 is 6, remainder 4
= a) 63 b) 6A c) 11100100 d) 64
:::

That last one is a lovely trap: 100 in denary is 64 in hex, and 100 in hex is 256.

## Learn only six by heart

A = 10, B = 11, C = 12, D = 13, E = 14, F = 15. If you panic: write A to F on the edge of the paper, as soon as you are allowed to begin.

## "Why do programmers use hex?"

::: Two right answers, one wrong one
? a) It is shorter, so easier to read and to copy down without mistakes. b) It is easy to convert to and from binary: one digit for each nibble. c) It takes up less memory.
= a and b. c is **wrong**, and appears every year: in the computer it is the same bits, whichever way we write them down
:::

## How many patterns?

n bits: 2 to the power of n patterns. The biggest number is one less, since 0 is there as well.

| Bits | Patterns | Biggest number |
| 4 | 16 | 15 |
| 8 | 256 | 255 |
| 10 | 1,024 | 1,023 |
| 16 | 65,536 | 65,535 |

::: How many bits do you need?
? a) for the days of a month (31) b) for a lottery with the numbers 1 to 59 c) for 1,000 runners’ numbers
5 bits: 32; 6 bits: 64; 10 bits: 1,024
= a) 5 b) 6 c) 10
:::

::: Ten seconds each: a warm-up for every lesson
? 11111111, 10000000, 00001111, 11110000, 10101010
= 255, 128, 15, 240, 170. Or in hex: FF, 80, 0F, F0, AA. Do you see how much easier the second row is to check?
:::
