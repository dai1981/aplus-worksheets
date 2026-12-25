## A tag on a kākāpō

Every kākāpō has a small radio on its back, and each radio has its own number. The radio knows no digits. It knows *beep* and *no beep*. Eight of these in a row are one **byte**, and that is enough for 256 different birds.

!bits 01101101 | 64 + 32 + 8 + 4 + 1 = 109

The places from right to left are 1, 2, 4, 8, 16, 32, 64, 128. You do not have to learn them. Start at 1 and keep doubling.

## Reading

::: Two at once
? 00101100 and 10000011
= 32 + 8 + 4 = 44, and 128 + 2 + 1 = 131
? Which one is odd? How can you tell without adding?
= 131. Its last bit is 1, and that is the only place that is worth an odd number
:::

## Writing, method 1: what fits?

Begin on the left. Does it fit? Then write 1 and take it away. If not, write 0.

| Place | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| left before | 150 | 22 | 22 | 22 | 6 | 6 | 2 | 0 |
| bit | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |

So 150 is 10010110.

## Writing, method 2: halve it

Halve again and again, and write down what is left over. Then read the leftovers **from the bottom up**.

| Halve | Result | Left over |
| 22 | 11 | 0 |
| 11 | 5 | 1 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

From the bottom: 10110, and with zeros in front 00010110.

::: Why does it work?
? What does the first leftover tell you?
= Whether the number is even or odd, and that is just the last bit. Halving then moves everything one place to the right, and the next bit comes to the end
:::

## Double without thinking

::: Push it along
? 00010110 is 22. What is 00101100?
= Everything has moved one place to the left, so each place is worth double: 44
? And what does a push to the **right** do to 00010111, which is 23?
= 00001011, which is 11. The last 1 falls off the edge, and with it the half
:::

## Why does it stop at 255?

All eight on: 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255. That makes 256 patterns, because 00000000 counts too.

::: Too many birds
? The number of birds in one register grows past 255. What can they do?
= Take one more bit: 9 bits give 512 patterns. In practice you take a second byte, and then there are 256 × 256 = 65 536
:::

## Let Python check you

```py
print(bin(150))
print(int("10010110", 2))
print(format(22, "08b"))
---
0b10010110
150
00010110
```

The **0b** in front only means "what follows is binary". Use this to check your homework, not to do it: in the test there is no Python.

## At home

Look for places where 255 or 256 turns up: colour sliders in a drawing program, a game with 255 of something, memory sizes. Ask yourself each time: how many bits are behind this?

## Try it yourself

Invent a code for lunch orders in one byte: 2 bits for the bread, 3 bits for the filling, 1 for butter, 2 for how many. How many fillings can you offer? What does your own order look like as eight bits?
