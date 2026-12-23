## Eight coins

Imagine a purse with exactly eight coins: **128, 64, 32, 16, 8, 4, 2, 1**. You have one of each. Every amount from 0 to 255 can be paid with them, and there is only **one** way to do it. A 1 says "this coin is on the table", a 0 says "it stays in the purse".

!bits 01011010 | 64 + 16 + 8 + 2 = 90

::: Read the bytes
? a) 00001111 b) 10000001 c) 01100100
a) 8 + 4 + 2 + 1 = 15
b) 128 + 1 = 129
c) 64 + 32 + 4 = 100
= 15, 129, 100
:::

## Two ways into binary

**From the left, with coins.** Always take the biggest that fits.

::: 173
173 − 128 = 45
64 does not fit
45 − 32 = 13
16 does not fit
13 − 8 = 5
5 − 4 = 1
2 does not fit
1 − 1 = 0
= 10101101
:::

**From the right, with halves.** Halve, note down the remainder, and read the remainders from **bottom to top**.

::: 45
45 → 22, remainder 1
22 → 11, remainder 0
11 → 5, remainder 1
5 → 2, remainder 1
2 → 1, remainder 0
1 → 0, remainder 1
= 101101, or 00101101 as a byte. Check: 32 + 8 + 4 + 1 = 45
:::

Why does this work? The first remainder tells you whether the number is odd, so it is the last bit. Halving then moves everything one place to the right, and the next question is the same again.

## Test yourself without a calculator

Three checks take five seconds:

- **Odd or even?** An odd number ends in 1.
- **Big or small?** From 128 on the first bit is a 1.
- **Eight bits?** Fill up with noughts on the left.

::: Find the slip without working it all out
? Somebody writes: a) 77: 01001100 b) 200: 01001000 c) 5: 101
= a) 77 is odd, but it ends in 0. b) 200 is over 128, so there must be a 1 at the front. c) The value is right, but for a byte you write 00000101
:::

## What a shift does

Push all bits one place to the left, and put a 0 at the end.

::: Watch
00010110 = 16 + 4 + 2 = 22
00101100 = 32 + 8 + 4 = 44
= It has doubled. In our number system a nought at the end makes ten times as much, in binary **two** times
:::

::: And to the right?
? 00010110 → 00001011
8 + 2 + 1 = 11
= Halved. If a 1 drops off at the end, the half is lost: 23 becomes 11
:::

## Counting patterns

| Bits | How many patterns | Biggest number |
| 1 | 2 | 1 |
| 4 | 16 | 15 |
| 8 | 256 | 255 |
| 10 | 1,024 | 1,023 |
| 16 | 65,536 | 65,535 |

::: Why always one less?
= Because one pattern is used up for 0
:::

::: How many bits do you need?
? For the pupils of a school with 1,150 children, each with a number of their own.
10 bits: 1,024, not enough. 11 bits: 2,048
= 11 bits
:::

## Bletchley, 1944

**Tommy Flowers**, a Post Office engineer from the East End of London, was sure that valves could be used as switches. His bosses doubted it. He paid for some of the parts himself, and after eleven months of work **Colossus** was ready. It read 5,000 characters a second from paper tape: hole or no hole, 1 or 0. It helped to read the messages of the German High Command. After the war it was kept secret for some thirty years. When Flowers asked a bank for a loan in order to build a computer, they refused: they did not believe that such a machine could work. He was not allowed to say that he had already built ten.

!cells 1 0 1 1 0 | Five holes in a row on the tape made one character

::: How many characters were possible?
2 × 2 × 2 × 2 × 2 = 32
= 32. That is just enough for the 26 letters and a few signs
:::

## Why is this in your lessons at all?

Because *everything* in a computer is written like this, not only numbers: letters, pictures, songs, and the programs themselves. 01000001 can be the number 65, the letter A, or a dark dot in a picture. The bits don’t say which. The **program** has to know.
