## Very large and very small in the same box

The distance to the nearest star is about 40 000 000 000 000 km. A virus is about 0.000 000 1 m across. Nobody wants to write that many zeros, so scientists write 4 × 10¹³ and 1 × 10⁻⁷. Two short parts: the *digits* and *where the point goes*. Computers do just the same with powers of two.

**Before you start:** the Leaving Certificate asks you to know *that* real numbers exist as a data type and that computers have limits. The calculations on this page are **beyond** the specification. They are here for the curious, and for anyone who has wondered why 0.1 + 0.2 is not exactly 0.3.

## Binary with a point

To the left of the point the values double. To the right they halve.

| 8 | 4 | 2 | 1 | . | ½ | ¼ | ⅛ | 1/16 |
| 0 | 1 | 1 | 0 | . | 1 | 0 | 1 | 0 |

4 + 2 + 0.5 + 0.125 = 6.625. With the point always in the same place this is **fixed point**. It is simple and quick, but with 8 bits you get nothing above 15.9375 and nothing between 0 and 0.0625.

## Letting the point float

> value = mantissa × 2^exponent

The **mantissa** holds the digits, the **exponent** says how far and which way the point moves. Both are in two’s complement, so both can be negative.

::: Read a floating point number
? Mantissa 0.1101000, exponent 0011
exponent 0011 is 3: move the point 3 places to the right
0.1101 becomes 0110.1
4 + 2 + 0.5 = 6.5
= 6.5
:::

::: With a negative exponent
? Mantissa 0.1100000, exponent 1110
1110 is −8 + 4 + 2 = −2: move the point 2 places to the left
0.11 becomes 0.0011
0.125 + 0.0625 = 0.1875
= 0.1875
:::

Positive exponent, larger number, point to the right. Negative exponent, smaller number, point to the left. If your answer went the other way, you have moved it wrongly.

A mantissa that begins with 1 is negative: its first place is worth −1. So 1.0100000 is −1 + 0.25 = −0.75.

## Normalised: no wasted places

0.0011000 with exponent 5 and 0.1100000 with exponent 3 are the same number. The first one wastes two places. A **normalised** number begins with **0.1** if it is positive and with **1.0** if it is negative. Then the mantissa holds as many true digits as possible, and every number has only one form.

To normalise, move the point until it fits. For every place to the right you take 1 from the exponent, for every place to the left you add 1.

## Share out the bits

You have 12 bits. Do you give more to the mantissa or to the exponent?

- more **mantissa**: finer steps, more *precision*
- more **exponent**: larger and smaller numbers, more *range*

You cannot win both. An ordinary Python float has 64 bits: 53 for the precision, 11 for the exponent. That gives about 16 decimal digits.

And a tenth? In binary it is 0.000110011001100… without end. It has to be cut somewhere. The tiny error is why money should be counted in cents.

## Masks: working on single bits

Now something quite different that uses the same bytes. Eight lamps in a corridor are stored in one byte, one bit each. How do you change *one* lamp without touching the others? You use a second byte, a **mask**.

| Wish | Operation | Mask has a 1 where |
| switch on | OR | the lamp should go on |
| switch off | AND | the lamps should *stay as they are* |
| turn over | XOR | the lamp should change |
| ask “is it on?” | AND | the lamp you ask about |

!cells noidx lamps: 0 1 1 0 0 1 0 1 / mask: 0 0 0 0 1 0 0 0 / OR: 0 1 1 0 1* 1 0 1 | One lamp has been switched on. All the others kept their value.

```py
lamps = 0b01100101
print(format(lamps | 0b00001000, "08b"))
print(format(lamps & 0b11110000, "08b"))
print(format(lamps ^ 0b11111111, "08b"))
print(lamps & 0b00000100 != 0)
---
01101101
01100000
10011010
True
```

The last line asks whether the third lamp from the right is on. Python works out `&` before `!=`, so it does what you would expect. JavaScript does it the other way round and compares first. If you put brackets, `(lamps & 0b00000100) != 0`, it is right in both languages.

Masks are used wherever space is tight: in small controllers with sensors and motors, in network addresses (the “subnet mask”) and in file permissions.

## Check yourself

1. What is 101.011 in decimal?
2. Mantissa 0.1010000, exponent 0010: what is the value?
3. Which operation and which mask clear the four left-hand bits of a byte?

*Answers: 1. 5.375. 2. 2.5. 3. AND with 0000 1111.*
