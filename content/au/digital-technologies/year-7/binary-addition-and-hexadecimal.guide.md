## Two is already too much

In our numbers 9 is the last digit. After that you write 0 and carry one. In binary **1** is the last digit.

| Column | Write | Carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

```text
  0 1 0 1 1 0 1 1      91
+ 0 0 1 0 1 1 1 0      46
  -------------------
  1 0 0 0 1 0 0 1     137
```

::: Do it yourself
? 0011 + 0110 (3 + 6)
From the right: 1 · 1+1 → 0 carry 1 · 0+1+1 → 0 carry 1 · 0+0+1 → 1
= 1001, so 9
:::

Always check in decimal. It's the cheapest insurance there is.

## The bus is full

Eight seats. 200 + 100 is 300, but the greatest number with 8 bits is 255.

::: What's left?
? 11001000 + 01100100
= 1 00101100. The ninth bit doesn't fit: **overflow**. In the 8 seats there's 00101100, that's 44. And 300 − 256 is 44, too
:::

## Why hexadecimal?

Try to read this to somebody on the phone: 1101111010101101. Now split it into fours: **1101 1110 1010 1101**, and give each group one sign: **DEAD**. That's hexadecimal: 16 signs, 0–9 and then A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

::: Translate
? a) 0111 1100 b) A5 c) 1111 0000
= a) 7C b) 1010 0101 c) F0
:::

There's no calculating in this: every sign is always the same four bits. That's why programmers like it so much.

## Hex ↔ our numbers

The left digit counts **sixteens**, the right one **ones**.

::: 3B
3 × 16 = 48, and 48 + 11
= 59
:::

::: 200 in hex
? How many sixteens fit in?
200 is 12 × 16 with 8 left over
= C8
:::

::: Trick question: what's 10 in hex?
= sixteen
:::

## Colours of the outback

A colour on a web page is three times two hex digits: red, green, blue, each from 00 (off) to FF (full, 255).

| Code | Looks like |
| #FF0000 | pure red |
| #FFFFFF | white |
| #C1440E | red desert soil |
| #87CEEB | midday sky |

::: Which colour?
? a) #000000 b) #00FF00 c) #808080
= a) black b) bright green c) grey, as all three are the same
:::

::: How many colours are there?
256 × 256 × 256
= 16,777,216
:::

## Where else you'll see it

On the back of the router (*A4:5E:60:...*, the MAC address), in Wi-Fi keys, in error codes on a blue screen, in Minecraft.

## Mixer

Mix three colours of your surroundings as hex codes: a eucalyptus leaf, a school jumper, the sea. Guess first, then look at them in a colour picker on the computer. For **one** of them write out all 24 bits, and work out the decimal values. How much darker does it become if you halve all three numbers?
