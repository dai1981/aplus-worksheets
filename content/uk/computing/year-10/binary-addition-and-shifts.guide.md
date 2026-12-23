## Two skills, about four marks

In the exam you will be asked to add two 8-bit numbers, and to shift one. No calculator is allowed, and none is needed. What gets you the marks is **neat columns** and a few exact words.

## Adding, with the carries showing

```text
  carry   1 1 1 1 1 1
          0 1 0 1 1 1 0 1      93
       +  0 0 1 1 0 1 1 0      54
          1 0 0 1 0 0 1 1     147
```

::: Follow the columns from the right
1 + 0 → write 1
0 + 1 → write 1
1 + 1 → write 0, carry 1
1 + 0 + 1 → write 0, carry 1
1 + 1 + 1 → write 1, carry 1
0 + 1 + 1 → write 0, carry 1
1 + 0 + 1 → write 0, carry 1
0 + 0 + 1 → write 1
= 10010011, and 128 + 16 + 2 + 1 = 147
:::

**Hand in your check.** Turn both numbers into denary, add them, compare. It takes half a minute, and catches nearly everything.

::: Do this one yourself
? 01110011 + 00100110
115 + 38 = 153
128 + 16 + 8 + 1 = 153
= 10011001
:::

## Three numbers at once

Some papers do that. A column may then add up to 4, which is 100 in binary, so you would have to carry two places. Simply add the first two, and then the third to the result.

## How to word "overflow"

::: Which answer gets the mark?
? *Explain what is meant by an overflow error.*
a) "The number is too big."
b) "The result needs more bits than are available: the sum is larger than 255, which cannot be stored in 8 bits."
= b. The first one doesn’t say too big *for what*
:::

::: Does it overflow?
? 10110000 + 01010000
176 + 80 = 256
= Yes, just. 255 is the last one that fits
:::

## Shifts: the whole row moves

Think of eight people sitting on eight chairs. "Everybody two to the left!" Two fall off at the left end. On the right two chairs are free, and noughts sit down on them.

!cells 0 0 0 1 0 1 1 0 | before: 22

!cells 0 1 0 1 1 0 0* 0* | after a left shift of 2: 88

| Shift | Left | Right |
| 1 place | × 2 | ÷ 2 |
| 2 places | × 4 | ÷ 4 |
| 3 places | × 8 | ÷ 8 |
| 4 places | × 16 | ÷ 16 |

::: Which shift?
? a) multiply by 32 b) divide by 8
2 × 2 × 2 × 2 × 2 = 32
= a) 5 to the left b) 3 to the right
:::

## What falls off is gone

::: Right by 2
? 00101101
45 ÷ 4 = 11.25
= 00001011, that is 11. The two 1s which fell off were worth the 0.25. The shift gives a whole number: we say that **precision is lost**
:::

::: There and back
? Now shift 00001011 two to the left again. Do you get 45?
11 × 4 = 44
= No, 44. The noughts don’t know what was there before
:::

::: Left by 2
? 01100001 (97)
97 × 4 = 388
= 10000100, that is 132. A 1 fell off on the left, the most expensive one. That is an overflow
:::

## Why bother, when there is a times sign?

For a processor a shift is about the cheapest thing it can do. Compilers therefore quietly turn "× 8" into a shift. And with a mixture of shifting and adding you get other numbers too:

::: Times 10 without multiplying
? n × 10 is n × 8 + n × 2. Do it with 00000111.
7 × 8 = 56 : 00111000
7 × 2 = 14 : 00001110
56 + 14 = 70
= 01000110
:::

## Checklist

1. Eight digits in the answer? Put noughts in front.
2. Have you *said* in which direction, and how many places?
3. If something fell off: have you named it (overflow on the left, lost precision on the right)?
