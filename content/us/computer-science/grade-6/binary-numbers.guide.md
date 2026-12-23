## Eight switches: a byte

Now you work with a whole **byte**, that is, 8 bits. The place values are

**128 64 32 16 8 4 2 1**

You do not have to learn them by heart. Start at the right with 1 and double.

!bits 01011010 | Only the green places count.

::: Read it without a table
? 10010011
There are 1s at 128, 16, 2, and 1.
128 + 16 + 2 + 1 = 147
= 147
:::

**Work with what is missing.** 11111011 has a 0 only at the place of 4. All eight together are 255. So it is 255 − 4 = 251. Much quicker!

## Writing a number: two methods

### Method 1: Does it fit?

::: 178 in binary
? Go from left to right.
128 fits: 178 − 128 = 50. → 1
64 does not fit into 50. → 0
32 fits: 50 − 32 = 18. → 1
16 fits: 18 − 16 = 2. → 1
8 no, 4 no. → 0 0
2 fits: 0 is left. → 1
1 no. → 0
= 10110010
:::

### Method 2: Halve it

Divide by 2 and note the remainder. Read the remainders **from bottom to top**.

| Number | half | remainder |
| 13 | 6 | 1 |
| 6 | 3 | 0 |
| 3 | 1 | 1 |
| 1 | 0 | 1 |

From bottom to top: 1101. With 8 bits: 00001101. Why does it work? The first remainder tells you whether the number is odd, and that is just the last bit.

## Always check

Turn your answer back into decimal: 128 + 32 + 16 + 2 = 178. ✓ That takes ten seconds and finds nearly all mistakes. Also count: are there really **8** digits?

## How many numbers fit?

With *n* bits you can make 2^n patterns, because each bit doubles them.

- 7 bits: 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128 patterns: 0 to 127
- 8 bits: 256 patterns: 0 to **255**

::: 200 students
? Each student gets a number in binary. How many bits are needed?
7 bits: 128, too few. 8 bits: 256.
= 8 bits
:::

An old video game had 255 levels… and on level 256 the screen went crazy. The number did not fit into the byte any more. It jumped back to 0: this is called an **overflow**, like a car's odometer that goes from 99999 to 00000.

## Shift, and it doubles

Compare 00000110 (6) and 00001100 (12). All bits have moved one place to the left, and the number has *doubled*. In decimal a shift to the left multiplies by 10: 6 → 60. In binary it multiplies by 2.

::: Shift to the right
? 00010100 is 20. Shift by one place to the right. What do you get?
00001010 is 8 + 2
= 10, that is, half of it
:::

## From bits to files

| Unit | Size | Roughly |
| byte (B) | 8 bits | one letter |
| kilobyte (KB) | 1,000 bytes | half a page of text |
| megabyte (MB) | 1,000 KB | one minute of music |
| gigabyte (GB) | 1,000 MB | one hour of video |
| terabyte (TB) | 1,000 GB | 250,000 photos |

**Going to a smaller unit, multiply. Going to a larger one, divide.** The small unit needs the bigger number, just as 3 feet are 36 inches.

::: Will it fit?
? A USB stick has 8 GB free. A film has 1,500 MB. How many films fit?
8 GB = 8,000 MB. 8,000 ÷ 1,500 = 5.33…
= 5 films
:::

**Beware of b and B:** 80 Mb are mega*bits*. That is only 10 MB, because 8 bits make one byte. Internet companies like to advertise in bits, as the number looks bigger.

(Sometimes you will see 1 KB = 1,024 bytes. That is 2^10, the nearest power of 2. Here we use 1,000.)

## Everything becomes a number

- **Text:** A = 65 = 01000001, B = 66 = 01000010
- **Color:** red, green, blue, each from 0 to 255. (255, 255, 0) is yellow.
- **Sound:** the height of the wave, measured 44,100 times per second

The bits themselves do not know what they mean! 01000001 can be the number 65, the letter A, or a dark gray. The *program* decides how to read them.

**A puzzle:** Which 8-bit number stays the same if you read it backward and has exactly two 1s? There are four of them. Can you find them all? *(10000001 is 129, 01000010 is 66, 00100100 is 36, 00011000 is 24.)*
