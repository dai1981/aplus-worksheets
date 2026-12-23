## Abstraction: hiding what is not needed now

You drag a photo into a folder. Below it there are pixels, below them numbers, below them bits, below them voltages in transistors. Nobody thinks about all these levels at once. Leaving out details in order to concentrate on the idea is called **abstraction**, and bits are the lowest level in this course.

## Convert quickly and safely

::: 11100001 to decimal
? 128 64 32 16 8 4 2 1
128 + 64 + 32 + 1
= 225
:::

::: 69 to binary
? In 8 bits
69 − 64 = 5, 5 − 4 = 1, 1 − 1 = 0
Used: 64, 4, 1
= 01000101
:::

**Tricks for the multiple choice:**

- Odd number → the last bit must be 1. That alone often eliminates two answers.
- A 1 in front with 8 bits → at least 128.
- One more 0 on the right → twice as large. 1011 is 11, so 10110 is 22.
- 1111 is one less than 10000: 15 and 16.

::: Which is the largest?
? 1001101, 0111111, 1010000 (all with 7 bits)
Compare from the left, as with decimal numbers.
0… drops out. 100… against 101…
= 1010000 (it is 80; the others are 77 and 63)
:::

## How many bits do I need?

n bits have 2^n patterns. Learn this row by heart:

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 2^n | 16 | 32 | 64 | 128 | 256 | 512 | 1,024 |

::: IDs
? 700 students, each with a different binary ID. At least how many bits?
512 is too few. 1,024 is enough.
= 10 bits
:::

::: How much more?
? The IDs change from 6 to 9 bits. How many times as many are possible now?
Three more bits, each doubles: 2 × 2 × 2
= 8 times as many. (Not "3 more" and not "1.5 times.")
:::

Do not mix up the two questions:

- *How many* different values? 2^n
- What is the *largest* number, starting from 0? 2^n − 1

## Overflow

!cells 15: _ 1* 1* 1* 1* noidx / 16: 1! 0 0 0 0 noidx | A counter with four bits has no place for the fifth one.

If a language gives each whole number a fixed number of bits, there is a largest number. Beyond it an **overflow** error happens. Other languages take as many bits as they need. Then only the memory is the limit.

On the exam this is written as: *"In some languages integers are represented by a fixed number of bits … In other languages the range is limited only by the size of the memory."* Both sentences are right!

## Round-off

Real numbers are stored with a limited number of bits, too. {1/3} in decimal is 0.333…, and you have to stop somewhere. In binary this happens even with 0.1.

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
---
0.30000000000000004
False
```

::: Overflow or round-off?
? (a) 1,000 times 0.1 added up gives 99.9999999999986. (b) A counter jumps from 255 to 0.
= (a) round-off (b) overflow. First kind: slightly *imprecise*. Second kind: completely *wrong*.
:::

## The same bits, another meaning

01000001 can be the number 65, the letter A, or a certain brightness. *How a program interprets it* depends on the program, not on the bits.

::: Find the correct sentences
? (I) Bits that stand for a color can also stand for a number. (II) You can see from the bits themselves what they mean. (III) A video consists of bits as well.
= I and III
:::

## Analog and digital

Temperature, loudness, and brightness change without steps: **analog**. A computer takes **samples** at fixed moments and stores each one as a number. Between two samples you know nothing. Therefore digital data is always an *approximation* of the real thing.

::: What gets better, what gets worse?
? A temperature sensor measures each minute instead of each hour.
60 times as many samples
= A more exact picture of the day, but 60 times as much data to store.
:::

## Binary in code

```csp
PROCEDURE toDecimal(bits) {
  value ← 0
  FOR EACH b IN bits {
    value ← value * 2 + b
  }
  RETURN(value)
}
DISPLAY(toDecimal([1, 0, 1, 1]))
---
11
```

Trace it: 0, 1, 2, 5, 11. *Double, plus the next bit.* This is the fastest way in your head, too. Try 110101 with it: 1, 3, 6, 13, 26, 53.

**One-minute drill:** throw a coin eight times. Heads = 1, tails = 0. Convert with "double plus next." Then backward by subtracting. Do that five times and binary questions will be points you get for free.
