## Adding, but only up to one

You have known how to add since Grade 1. If the digits come to ten or more, you carry one. In binary the ten is simply a **two**.

| Sum | Write | Carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

That is the whole table. In Grade 3 you had to learn a hundred sums.

::: From right to left
? 0101 + 0011
1 + 1: write 0, carry 1. 0 + 1 + 1: write 0, carry 1. 1 + 0 + 1: write 0, carry 1. 0 + 0 + 1: write 1.
= 1000, and 5 + 3 is indeed 8
:::

Always check with ordinary numbers. That takes ten seconds.

## When it overflows

A box of eight bits holds at most 255. If you add 1 to 11111111, the result needs a ninth place, and there is none. The 1 falls off the edge, 00000000 remains. That is **overflow**.

You know it from the mileometer of an old bakkie: after 99 999 comes 00 000, although it has not become new.

::: Does it fit into 8 bits?
? 200 + 60
260 is more than 255.
= No: overflow. What remains is 260 − 256 = 4.
:::

A robot which counts the turns of its wheels in 8 bits believes after 256 turns that it is back at the start. That is why programmers choose larger boxes.

## Hexadecimal: four at a time

Nobody likes reading 10111100. So one groups four bits each and gives every group *one* sign. There are 16 groups, so after 9 it goes on with letters:

| A | B | C | D | E | F |
| 10 | 11 | 12 | 13 | 14 | 15 |

::: Binary to hex
? 1011 1100
1011 = 11 = B; 1100 = 12 = C
= BC
:::

::: Hex to decimal
? 2F
2 × 16 = 32; F = 15; 32 + 15
= 47
:::

::: Decimal to hex
? 100
16 fits into 100 six times, with 4 left over
= 64 in hex. Beware: this is *not* sixty-four!
:::

## Where does one meet it?

In **colours**. `#FF8C00` means: red FF (as much as possible), green 8C, blue 00. That is orange. In the CSS of your web pages you will use this next.

| Code | Colour |
| #000000 | black: no light at all |
| #FFFFFF | white: all of it |
| #808080 | grey: the same of each |

::: Which one is darker?
? #202060 or #A0A0F0
Smaller numbers, less light.
= #202060
:::

Multicoloured LED strips on a robot understand exactly the same codes.

## Three traps

1. Reading **10** in hex as ten. It is sixteen. Therefore write a small 16 below or 0x in front: 0x10.
2. Grouping from the left. Always begin on the **right** and fill up with zeros on the left.
3. Forgetting to carry when three ones meet.

::: Fill up
? 110101 in hex
From the right: 0101 and 11, filled up 0011
= 35
:::

## Colour mixing by numbers

Find out the exact colours of something from here: the six colours of the South African flag, a shweshwe cloth, the sunset over the vlei. Guess the hex code first, *then* try it on a web page or in a colour picker until it matches. Note guess and result. After ten colours you will see: your eye has learnt to read hexadecimal. Make a small colour chart out of it, with names that you invent, for your next web page.
