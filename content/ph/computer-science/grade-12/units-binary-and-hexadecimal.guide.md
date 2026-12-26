## Where a technician meets these numbers

Not in an exam room. In the shop:

- on a box: *16 GB RAM*; on a contract: *100 Mbps*
- in a subnet mask: 255.255.255.192
- on the label of a network card: `3C:7A:8F:01:D2:4E`
- on a blue screen: `0x0000007B`

Four places, four times you need units, binary or hexadecimal.

## Why your 100 Mbps feels like 12

The provider counts **bits**, your download window counts **bytes**. One byte has eight bits.

::: How long for the ISO?
? A line does 100 Mbps. An ISO file has 5 GB. How long at best?
100 ÷ 8 = 12.5 MB per second
5 GB = 5,000 MB; 5,000 ÷ 12.5 = 400 seconds
= about 6 min 40 s, if nobody else is on the line
:::

A small **b** is a bit, a big **B** is a byte. A technician who can explain this to an angry customer has already done half of the repair.

## The missing gigabytes

“I bought a 500 GB disk and Windows shows 465!” Nobody stole anything. The maker counts 1 KB as 1,000 bytes. Windows counts in steps of 1,024 but writes the same letters. The number of bytes is the same. In our practice questions, one step is 1,000.

## Eight switches

Each bit is worth twice as much as its neighbor on the right.

!bits 11000000 | 128 + 64 = 192: you know this number from subnet masks and from 192.168.

**From decimal to binary:** does 128 fit? If yes, write 1 and subtract. Then 64, then 32, down to 1.

::: 172 in binary
? Which switches are on?
172 − 128 = 44; 64 does not fit; 44 − 32 = 12
16 does not fit; 12 − 8 = 4; 4 − 4 = 0
= 10101100
:::

## The masks are only nine

In a mask all ones stand on the left. So the last number can only be one of these:

| Ones | Number |
| 0 | 0 |
| 1 | 128 |
| 2 | 192 |
| 3 | 224 |
| 4 | 240 |
| 5 | 248 |
| 6 | 252 |
| 7 | 254 |
| 8 | 255 |

If somebody has typed 255.255.255.**190**, you know without calculating that it is a typing mistake.

## Hexadecimal: four bits in one sign

A nibble has 16 patterns, but we own only ten digits. So A to F help out: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

1. Cut the byte in the middle: 1010 | 1100
2. Read each half: 10 and 12
3. Write the signs: **AC**

Backward it is just as easy: `3C` is 0011 and 1100, so 00111100. In decimal: 3 × 16 + 12 = 60.

A MAC address has six such pairs, which makes 48 bits. The first three pairs tell you the maker of the card. That helps when a device you do not know shows up in the list of the router.

## Three traps

- Hex 10 is not ten. It is sixteen.
- Do not drop the zeros in front: a byte has **eight** places.
- From bits to bytes you divide by 8, not by 10 and not by 1,000.

## Speed drill for the queue

Read the plate numbers of passing cars. Take the last two digits, turn them into binary before the car is gone, then into hex. After a week you will be faster than with a calculator, because the calculator is in your bag.
