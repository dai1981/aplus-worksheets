## Column addition, only with less to learn

You learnt column addition in primary school. In binary it is the same, but the times when you carry come sooner: at **two**, not at ten.

| Column adds up to | Write | Carry |
| 0 | 0 | 0 |
| 1 | 1 | 0 |
| 2 | 0 | 1 |
| 3 | 1 | 1 |

Four lines. That is the entire table!

```text
    0 0 1 1 0 1 1 0      54
 +  0 0 0 1 1 1 0 0      28
 c    1 1 1 1
    0 1 0 1 0 0 1 0      82
```

The row *c* shows the carries.

::: Check it in our numbers
64 + 16 + 2 = 82
54 + 28 = 82
= Right
:::

**Go from right to left**, and always write the carry down, above or below. Most mistakes are forgotten carries.

::: Your turn
? 01001011 + 00101110
75 + 46 = 121
64 + 32 + 16 + 8 + 1 = 121
= 01111001
:::

## When eight boxes aren’t enough

::: 11001000 + 01100100
200 + 100 = 300
? The biggest number in a byte is 255. What happens?
= Out comes 1 00101100. The 1 at the front has no box, and is lost. In the byte there stands 00101100, and that is 44
:::

This is called an **overflow**. It is not just theory. In 1996 a new European rocket, Ariane 5, broke up less than a minute after launch, since a number was too large for its 16 boxes. Nobody was on board, but rocket and satellites, worth hundreds of millions of pounds, were gone.

::: Spot it without adding
? Do you get an overflow? a) 10000000 + 10000000 b) 01111111 + 00000001
a) 128 + 128 = 256
b) 127 + 1 = 128
= a) yes b) no
:::

## Why on earth sixteen?

Nobody can remember 1101011010110010, or read it out over the phone. So we cut it into fours (**nibbles**), and give each group *one* sign. With four bits there are 16 patterns, so we need 16 signs. After 9 we simply go on with letters.

| Dec | Bin | Hex | | Dec | Bin | Hex |
| 0 | 0000 | 0 | | 8 | 1000 | 8 |
| 1 | 0001 | 1 | | 9 | 1001 | 9 |
| 2 | 0010 | 2 | | 10 | 1010 | A |
| 3 | 0011 | 3 | | 11 | 1011 | B |
| 4 | 0100 | 4 | | 12 | 1100 | C |
| 5 | 0101 | 5 | | 13 | 1101 | D |
| 6 | 0110 | 6 | | 14 | 1110 | E |
| 7 | 0111 | 7 | | 15 | 1111 | F |

::: The monster from above
1101 | 0110 | 1011 | 0010
? In hex?
= D6B2. Sixteen signs have turned into four
:::

## Hex ↔ our numbers

The left digit is worth 16 each, the right one 1 each.

::: There and back
? a) 3C b) A7 c) 90 in hex d) 250 in hex
a) 3 × 16 + 12 = 60
b) 10 × 16 + 7 = 167
c) 90 = 5 × 16 + 10
d) 250 = 15 × 16 + 10
= a) 60 b) 167 c) 5A d) FA
:::

::: Watch out
? What is hex 10? And hex FF?
15 × 16 + 15 = 255
= 16, and 255: the biggest byte
:::

If you are stuck, take the detour through binary: hex → fours → eight bits → place values. It always works.

## Where you meet hex

**On web pages.** `#C8102E` is a red. C8 red, 10 green, 2E blue.

::: How much red?
12 × 16 + 8 = 200
? And what are #000000, #FFFFFF, #808080?
= 200 out of 255. Black, white, a medium grey: when all three are equal, there is no hue
:::

**On the sticker of your router**: a MAC address like 3C:5A:B4:01:9F:E2. Six pairs, so 48 bits.

::: Is hex "shorter" for the computer?
= No. The computer only ever has the bits. Hex is a kindness to **people**
:::
