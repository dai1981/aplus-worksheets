## An odometer with only two digits

In an old ute the kilometre counter clicks from 9 to 0, and the wheel next to it moves on by one. Now imagine wheels that only have **0** and **1** on them. It clicks over all the time:

| Our number | Wheels |
| 0 | 0000 |
| 1 | 0001 |
| 2 | 0010 |
| 3 | 0011 |
| 4 | 0100 |
| 7 | 0111 |
| 8 | 1000 |

The first wheel from the right turns every time, the next one every second time, the next every fourth time. That's where 1, 2, 4, 8 come from.

::: What comes after 1011?
? The last two wheels are at 1, so both click over.
= 1100
:::

## Eight wheels: a byte

!bits 10010110 | 128 + 16 + 4 + 2 = 150

::: Read
? a) 00001111 b) 01000001 c) 10000000
= a) 15 b) 65 c) 128
:::

::: What's the biggest one?
? 11111111
128 + 64 + 32 + 16 + 8 + 4 + 2 + 1
= 255. And with the 0 that makes **256** different numbers
:::

## The other way: like a cash register

Pay an amount with the notes 128, 64, 32, 16, 8, 4, 2, 1. There's only **one** of each.

::: 172
172 − 128 = 44. 64 no. 44 − 32 = 12. 16 no. 12 − 8 = 4. 4 − 4 = 0.
= 10101100
:::

**Check:** add it up again. 128 + 32 + 8 + 4 = 172. It takes five seconds and saves you the mark.

::: Where's the mistake?
? Someone writes 5 as *101*. The task says 8 bits.
= The value's right, but there are noughts missing in front: 00000101
:::

## A 0 at the end

::: Compare
? 00000110 and 00001100
= 6 and 12. If everything moves one place to the left, the number **doubles**. In our numbers it becomes ten times as big
:::

## Everything is a number, says who?

01000001 is 65. It's also the letter **A**. It's also a dark grey. Or a moment of a song. The bits are always the same.

| The program says | Then 01000001 is |
| number | 65 |
| text | A |
| shade from 0 (black) to 255 (white) | dark grey |

::: What would a photo look like if you opened it as text?
= A wild jumble of signs. The bits are all right, only the glasses are the wrong ones
:::

## Why does your game stop at 255?

Some old games only had one byte for a counter. After 255 came ... 0! All the coins gone. Today counters have 32 bits or more, but every counter has an end somewhere.

## Build the odometer

Cut four strips of paper with 0 and 1 on them, put them through slits in a card and count from 0 to 15. Do you feel the rhythm? Then a challenge for two: one names a number under 256, the other writes the byte. Every third one is done the other way round. Whoever's first to get five in a row without a mistake may set the next rule.
