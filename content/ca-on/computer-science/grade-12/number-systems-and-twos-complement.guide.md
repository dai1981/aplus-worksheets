## How do you write −5 without a minus sign?

A register has zeros and ones, no room for a little dash. So a pattern of bits has to *mean* something negative. There were several ideas. One of them won, and every computer you know uses it.

## First idea: a sign bit

In **sign and magnitude** the first bit is the sign: 0 for plus, 1 for minus. The rest is the number. 00000101 is 5, 10000101 is −5. It’s easy to read, but it has two flaws:

- There are two zeros: 00000000 and 10000000.
- You can’t simply add. 5 + (−5) would be 10001010, which means −10. <!--wrong-->

## The idea that won: a negative place value

In **two’s complement** the first place of 8 bits is worth **−128**. All the others stay as they were.

!cells place: −128 64 32 16 8 4 2 1 / bits: 1* 1* 1* 1* 1* 0 1* 1* noidx | −128 + 64 + 32 + 16 + 8 + 2 + 1 = −5

Now there’s only one zero, and the adder that is already in the chip works for negative numbers, too, without any change.

## Making a number negative

**Flip every bit, then add 1.**

::: −44 in 8 bits
? Begin with 44
00101100
Flip: 11010011
Add 1: 11010100
Check: −128 + 64 + 16 + 4
= 11010100 is −44
:::

A quicker way on paper: go from the right, copy everything up to and including the **first 1**, then flip the rest. 00101**100** becomes 11010**100**.

It works in both directions. Do the same with −44 and you get 44 back.

## Why flip and add 1?

A number plus its flipped version is always 11111111, because in each column exactly one of the two is 1. And 11111111 is −1. So n + (flipped n) = −1, which gives flipped n + 1 = −n. That’s the whole proof.

## Subtracting by adding

27 − 44 is 27 + (−44):

!cells 27: 0 0 0 1 1 0 1 1 / −44: 1 1 0 1 0 1 0 0 / sum: 1* 1* 1* 0* 1* 1* 1* 1* noidx | −128 + 64 + 32 + 8 + 4 + 2 + 1 = −17

If a ninth bit falls off at the left, you may forget it. Here that isn’t an error.

## When is it an overflow, then?

| Bits | Smallest | Largest |
| 4 | −8 | 7 |
| 8 | −128 | 127 |
| 16 | −32768 | 32767 |
| 32 | −2147483648 | 2147483647 |

There’s one more negative number than positive ones, because the zero takes a place on the positive side.

The rule for signed numbers: **if two numbers with the same sign give a result with the other sign, there was an overflow.** 100 + 100 would be 11001000, and that means −56. With different signs an overflow can’t happen.

```py
def signed(bits):
    n = int(bits, 2)
    if bits[0] == "1":
        n -= 2 ** len(bits)
    return n

print(signed("11010100"), signed("01111111"), signed("10000000"))
print(signed(format((100 + 100) % 256, "08b")))
---
-44 127 -128
-56
```

The function shows a third way to read it: take the value without a sign and subtract 256.

## Hexadecimal for signed numbers

FF is −1, 80 is −128, 7F is 127. If the first hex digit is **8 or more**, the number is negative. That’s enough to read a memory dump at a glance.

## And decimals?

| | Fixed point | Floating point |
| Idea | the point always sits at the same place | mantissa × 2 to a power |
| 5.75 in binary | 101.11 | 1.0111 × 2² |
| Good for | money, sensors | very large and very small numbers |

```py
print(0.1 + 0.2)
print(0.5 + 0.25)
---
0.30000000000000004
0.75
```

A half and a quarter have an exact place value in binary. A tenth hasn’t, just as a third has no end in decimal. So never compare floats with ==. Ask whether the difference is tiny, and count money in cents.

## A clock with 16 hours

Draw a circle with the numbers 0000 to 1111 around it. Write 0 to 7 clockwise from the top and −1 to −8 the other way. Adding means walking clockwise. Where do you cross the line of an overflow? Once you’ve drawn this picture, you can throw the rules away, because you can *see* them.
