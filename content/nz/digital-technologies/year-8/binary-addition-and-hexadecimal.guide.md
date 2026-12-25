## The bike with three wheels of numbers

The counter on an old exercycle turns from 9 to 0 and pushes the next wheel on by one. Binary does the same, only much sooner: from **1** to 0, and carry one.

| Sum | Write | Carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

These four lines are all there is to learn.

## In columns, from the right

```text
  carry   1 1 1 1
          0 0 1 0 1 1 0 1     45
        + 0 0 0 1 0 1 1 0     22
        -----------------
          0 1 0 0 0 0 1 1     67
```

::: Check it like an engineer
? You do not trust the row at the bottom. How do you test it?
= Turn all three into decimal: 45 + 22 = 67, and 01000011 is 64 + 2 + 1 = 67
:::

Most mistakes happen where a carry **meets two ones**. Write the carries down, always, even when it seems babyish.

## When it spills over

::: Too big for the box
? 11001000 + 01100100 in eight bits. (That is 200 + 100.)
= The true answer is 100101100, nine bits. The ninth has no room and falls off. What is left is 00101100, or **44**
:::

300 − 256 = 44. That is an **overflow**. The computer does not complain. It gives you 44 and carries on. In 1996 a rocket went off course less than a minute after take-off because a number did not fit into its box.

## Hexadecimal: binary for tired eyes

Read this aloud: 1101011010011110. Now this: **D69E**. It is the same number. One hex digit stands for exactly four bits, a **nibble**.

| Hex | Decimal | Bits |
| 8 | 8 | 1000 |
| 9 | 9 | 1001 |
| A | 10 | 1010 |
| B | 11 | 1011 |
| C | 12 | 1100 |
| D | 13 | 1101 |
| E | 14 | 1110 |
| F | 15 | 1111 |

0 to 9 are the same as always. After 9 come six letters.

::: Four at a time
? Turn 10110111 into hex. Turn 3E into bits.
= 1011 is B and 0111 is 7: **B7**. 3 is 0011, E is 1110: **00111110**
:::

Always make the groups **from the right**. 110101 is 11 | 0101, so 35 in hex and not D1.

## Hex and decimal

The left digit counts sixteens, the right digit counts ones.

::: There and back
? What is 5C? What is 170 in hex?
= 5 × 16 + 12 = 92. 170 = 10 × 16 + 10, so AA
? Somebody says "10 in hex is ten". Is it?
= It is one sixteen and no ones: 16
:::

## Where you have seen it

| Example | What it is |
| #00843D | a green on a web page: red 00, green 84, blue 3D |
| B8:27:EB:… | the number of a network card |
| 0x1F600 | the number of a smiling face |

::: Mix a colour
? What do you see with #000000, #FFFFFF, #FF0000?
= Black (no light at all), white (all the light), pure red
:::

## At home

Look up the colours of your team or your iwi's flag as hex codes. Then change one digit at a time in a drawing program. Which digit changes the colour a lot, and which hardly at all? (The left one of each pair is worth sixteen times as much.)

## Try it yourself

1. 01011011 + 00110111. Check it in decimal.
2. Which two hex digits make the biggest byte?
3. Is 9 + 9 in hex 18, 12 or 1B? *(9 + 9 = 18 = 16 + 2, so 12.)*
