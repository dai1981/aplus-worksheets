## Where do you put the minus sign?

In a byte there are only zeros and ones. There is no third sign for minus. Engineers found a trick that is almost too simple: let the **first bit count as a debt**.

| Bit | Worth in ordinary binary | Worth in two’s complement |
| first | 128 | −128 |
| the other seven | 64 32 16 8 4 2 1 | the same |

So 10000101 is −128 + 4 + 1 = −123. If the first bit is 0, nothing changes and you read the number as always.

- smallest: 10000000 = −128
- largest: 01111111 = 127
- minus one: 11111111, because −128 + 127 = −1

## Reading: one line of addition

::: What is 11110001?
? 8-bit two’s complement
−128 + 64 + 32 + 16 + 1
64 + 32 + 16 + 1 = 113
−128 + 113 = −15
= −15
:::

You do not have to flip anything for this direction. Many students do, and forget the 1 at the end. Adding the place values is safer.

## Writing: flip and add 1

::: Write −46 in 8 bits
? Start with the positive number.
46 = 32 + 8 + 4 + 2, so 00101110
flip every bit: 11010001
add 1: 11010010
= 11010010
:::

Check it with the other method: −128 + 64 + 16 + 2 = −46. Both roads meet, so you can be sure.

**The shortcut for quick heads:** copy the positive number from the right up to and including the first 1, then flip the rest. For 00101110 you keep `10` and flip `001011` to `110100`.

## Why anybody would do this

Because now a computer needs no machine for subtraction. 49 − 56 is 49 + (−56), and it uses the same circuit that adds.

!cells noidx 49: 0 0 1 1 0 0 0 1 / −56: 1 1 0 0 1 0 0 0 / sum: 1* 1* 1* 1* 1* 0* 0* 1* | −128 + 64 + 32 + 16 + 8 + 1 = −7

If a ninth bit appears on the left, it is thrown away. Try 50 + (−28): the carry falls out and 00010110 = 22 remains.

There is a limit, though. 100 + 60 = 160 does not fit into a range that ends at 127. The computer would show −96. A result with the wrong sign is the mark of **overflow**.

## More bits, wider range

With n bits you get from −2^(n−1) to 2^(n−1) − 1. For 4 bits this is −8 to 7, for 6 bits −32 to 31. There is always one more negative number than positive ones, since 0 takes a place on the side that starts with 0.

```py
for bits in (4, 6, 8):
  print(bits, "bits:", -2 ** (bits - 1), "to", 2 ** (bits - 1) - 1)

code = "11010010"
value = int(code, 2)
if code[0] == "1":
  value = value - 256
print(value)
---
4 bits: -8 to 7
6 bits: -32 to 31
8 bits: -128 to 127
-46
```

## The same byte can be a letter

01000001 is 65. In a text file it is the letter A. Nothing in the byte says which is meant. The program that opens the file decides. That is why a picture opened in a text editor looks like rubbish.

**Extended ASCII** gives one byte to each character. The codes 0 to 127 are the old ASCII table, 128 to 255 hold extra signs such as é or £.

::: Read the message
? 01001101 01010010 01010100
01001101 = 64 + 8 + 4 + 1 = 77, that is M
01010010 = 64 + 16 + 2 = 82, that is R
01010100 = 64 + 16 + 4 = 84, that is T
= MRT
:::

To count from A quickly, write the last five bits as a number: they give the place in the alphabet. 01101 is 13, and M is the 13th letter.

The digit "5" has the code 53, not 5. A character and a number are different, and the program must convert between them.

## Watch the question

"8-bit" means write all eight. "In two’s complement" means the first bit is negative. Without these words, 11010010 is simply 210.
