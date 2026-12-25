## How do you write “minus” with only 0 and 1?

A thermometer on Mount Leinster shows −5. In memory there is no minus sign. There are eight little switches, and that is all. So people had to agree on how to read them.

The Leaving Certificate wants you to be at home in binary, hexadecimal and decimal. Negative numbers go a step further than you strictly need, but they explain so many strange bugs that they are worth an hour.

## First try: a bit for the sign

Let the first bit mean plus (0) or minus (1) and the other seven the size. This is **sign and magnitude**. −5 is 1000 0101.

It is easy to read and it has two faults. There are two zeros, 0000 0000 and 1000 0000. And ordinary adding no longer works: 5 plus −5, column by column, gives 1000 1010, which would be −10.

## Better: make the first place negative

In **two’s complement** the place values stay as they are, except the first, which is worth **minus** 128.

| −128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

−128 + 64 + 32 + 16 + 8 + 2 + 1 = −5.

If the first bit is 1, the number is negative. The smallest is 1000 0000 = −128 and the largest 0111 1111 = 127. With *n* bits you get from −2^(n−1) up to 2^(n−1) − 1. There is one more on the negative side, because zero sits with the positive ones.

## From positive to negative

**Flip every bit, then add 1.**

::: Write −44
? In eight bits
44 = 32 + 8 + 4: 0010 1100
flip: 1101 0011
add 1: 1101 0100
check: −128 + 64 + 16 + 4 = −44
= 1101 0100
:::

There is a shortcut. Starting from the right, copy everything up to and including the *first 1*, and flip the rest. 00101**100** becomes 11010**100**.

**Why does it work?** A number plus its flipped version is always 1111 1111, for in each column stands exactly one 1. Read as two’s complement, 1111 1111 is −1. So *n + flipped = −1*, and therefore *flipped + 1 = −n*. That is the whole proof.

And it works in both directions. Flip 1101 0100 and add 1, and you are back at 44.

## Subtract by adding

The great gain: the processor needs no circuit for subtracting. It turns 20 − 44 into 20 + (−44).

!cells noidx 20: 0 0 0 1 0 1 0 0 / -44: 1 1 0 1 0 1 0 0 / sum: 1* 1* 1* 0* 1* 0* 0* 0* | −128 + 64 + 32 + 8 = −24. Correct.

Sometimes a ninth bit drops out on the left. With 44 − 20 you get 1 0001 1000. Throw the ninth bit away, and 0001 1000 = 24 is right. Here that is *not* an error.

## So when is it an error?

If two **positive** numbers give a negative one, or two negatives a positive one.

::: 100 + 50
? In eight bits, two’s complement
0110 0100 + 0011 0010 = 1001 0110
read: −128 + 16 + 4 + 2 = −106
= Overflow. The true result, 150, is larger than 127.
:::

This happens in real life. In 1996 the first Ariane 5 rocket was lost about 40 seconds after take-off, because a large number was squeezed into 16 bits with a sign, and it did not fit. And in many systems the time is counted in seconds since 1970 in 32 bits with a sign. In January 2038 that counter will jump to the year 1901, unless the program has been changed before then.

## The same byte, three readings

The bits 1101 0100 can mean 212, or −44, or the character Ô. The memory does not know which. The **data type** in the program decides. If you see a crazy number, ask: *Is somebody reading these bits in the wrong way?*

In hex the byte is D4. A first hex digit from 8 to F tells you at once that a number in two’s complement is negative.

## Let Python check

```py
def to_twos(n):
  return format(n % 256, "08b")

print(to_twos(-44), to_twos(-5), to_twos(127), to_twos(-128))
print(int("11010100", 2) - 256)
---
11010100 11111011 01111111 10000000
-44
```

The `% 256` does the work. A negative number is stored as *256 minus its size*. 256 − 44 = 212, and 212 in binary is 1101 0100. That is a third way of seeing the same thing.

## Check yourself

1. What is 1111 0110 in two’s complement?
2. Write −20 in eight bits.
3. What range do you have with 5 bits?

*Answers: 1. −10. 2. 1110 1100. 3. From −16 to 15.*
