## The bargain

With 8 bits you can write 256 numbers, no more. You choose only *which* ones. Fixed point spreads them evenly. Floating point puts many close to zero, and few far out, and so reaches enormously far.

!draw 440 110 ; - 20,30 420,30 K 2 ; - 20,85 420,85 K 2 ; - 40,24 40,36 B 2 ; - 80,24 80,36 B 2 ; - 120,24 120,36 B 2 ; - 160,24 160,36 B 2 ; - 200,24 200,36 B 2 ; - 240,24 240,36 B 2 ; - 280,24 280,36 B 2 ; - 320,24 320,36 B 2 ; - 360,24 360,36 B 2 ; - 400,24 400,36 B 2 ; - 30,79 30,91 R 2 ; - 34,79 34,91 R 2 ; - 38,79 38,91 R 2 ; - 44,79 44,91 R 2 ; - 52,79 52,91 R 2 ; - 60,79 60,91 R 2 ; - 76,79 76,91 R 2 ; - 92,79 92,91 R 2 ; - 124,79 124,91 R 2 ; - 156,79 156,91 R 2 ; - 220,79 220,91 R 2 ; - 284,79 284,91 R 2 ; - 412,79 412,91 R 2 ; t 60 16 "fixed point" 12 ; t 66 70 "floating point" 12 | Between the marks there is nothing. Whatever falls there is rounded.

## Reading: four steps that always work

*8-bit mantissa, 4-bit exponent, both in two’s complement.*

::: 01011000 0011
1 Exponent: 0011 is 3
2 Mantissa with its point: 0.1011000
3 Move the point 3 to the right: 0101.1000
4 Read: 4 + 1 + 0.5
= 5.5
:::

::: Negative exponent: 01100000 1110
Exponent: 1110 is −8 + 4 + 2 = −2
0.1100000, point 2 to the *left*: 0.001100000
0.125 + 0.0625
= 0.1875
:::

::: Negative mantissa: 10110000 0010
Exponent 2; 1.0110000 → 101.10000
−4 + 1 + 0.5
= −2.5. The first bit is negative, wherever it goes
:::

## Writing: backwards

::: 6.75, normalised
4 + 2 + 0.5 + 0.25 → 0110.11
Move the point until there is 0.1 at the front: 0.11011, 3 places
= Mantissa 01101100, exponent 0011
:::

::: −3.5
+3.5 is 011.1, so 0.111 with exponent 2: 01110000
Flip and add 1: 10001111 + 1 → 10010000
= 10010000 0010. Check: 100.10000 is −4 + 0.5 = −3.5
:::

## Normalising: why at all?

00010110 0100 and 01011000 0010 are the same number, 2.75.

::: Check, then say what is better about the second
0.0010110 by 4: 00010.110 → 2.75
0.1011000 by 2: 010.11000 → 2.75
= The second has no useless noughts at the front. So there is more room for significant digits at the back: **the greatest precision** for the number of bits. And every number has only *one* form, so that they can be compared
:::

::: Normalised or not?
? a) 0.1101000 b) 1.0110000 c) 1.1010000 d) 0.0110000
= a) and b) yes (0.1 and 1.0). c) and d) no
:::

## Where do you put your bits?

More for the **mantissa** → more precision. More for the **exponent** → a greater range. The sum is fixed. This is one of the most frequent two-mark questions.

::: The biggest with 8 + 4
? 01111111 0111
0.1111111 with exponent 7: 01111111
= 127. With 7 and 5 bits it would be 0.111111 times 2 to the 15, so 32,256, only much coarser
:::

## Adding

::: 0.1100000 (exponent 3) + 0.1000000 (exponent 1)
Make the exponents the same, the smaller up to the larger: 0.0010000 (exponent 3)
0.1100000 + 0.0010000 → 0.1110000
= 0.1110000, exponent 3: 7. Check: 6 + 1 = 7
:::

::: Python can’t do sums?
? `0.1 + 0.2 == 0.3` gives False. Why?
= 0.1 has no end in binary (0.000110011…), as {1/3} hasn’t in denary. So it is rounded. *Never* compare floats with `==`, but ask whether the difference is tiny
:::

## Masks: tools for single bits

| I want to | Take | Mask has |
| look at bits, or clear them | AND | 1 where something is to stay |
| set bits | OR | 1 where it is to become 1 |
| flip bits | XOR | 1 where it is to change |

::: Eight lamps, 10110010 (lamp 7 on the left, 0 on the right)
? a) Is lamp 5 on? b) Lamps 0 and 1 on c) All on ones off and the other way round
a) AND 00100000 → 00100000, not 0
b) OR 00000011 → 10110011
c) XOR 11111111 → 01001101
= a) yes b) 10110011 c) 01001101
:::

::: Arithmetic or logical shift?
? 11110100 (−12) one to the right
Logical: 01111010, that is 122. Arithmetic: 11111010
= Arithmetic keeps the sign bit: −6. With negative numbers only that is a division by 2
:::
