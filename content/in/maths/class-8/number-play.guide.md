## Why the last digits are enough

Is 7,35,918 divisible by 4? You need only look at 18, and the answer is no. But why may you simply forget 7,35,900?

A hundred can be divided by 4 with nothing left over, so any number of hundreds can too. Everything beyond the tens is harmless. For 8 you need three digits, because 100 is not a multiple of 8, but 1,000 is. This is the whole idea behind every test: throw away what is divisible for certain, and look at **what is left**.

| Divisor | Look at | because |
| 2, 5, 10 | the last digit | 10 is a multiple |
| 4, 25 | the last two | 100 is a multiple |
| 8, 125 | the last three | 1,000 is a multiple |
| 3, 9 | the digit sum | 9, 99, 999 are multiples |
| 11 | the digits in turn, + and − | 11, 99, 1,001 are multiples |

## The secret of the digit sum

Take 4,752. A thousand is 999 + 1, a hundred is 99 + 1, ten is 9 + 1.

- Nines: 4 × 999, 7 × 99 and 5 × 9
- Left over: 4 + 7 + 5 + 2

The first line is full of nines. So 4,752 leaves the same remainder as 4 + 7 + 5 + 2 = 18. Divided by 9 that is 0, and the number is divisible.

::: What is the remainder of 83,516 divided by 9?
? No long division
8 + 3 + 5 + 1 + 6 = 23
2 + 3 = 5
= Remainder 5
:::

Adding until one digit is left gives the **digital root**. Indian scholars such as Aryabhata II used it to check large multiplications.

::: Is 487 × 326 = 1,58,862 possible?
? Check with digital roots
487: 19, 10, 1. And 326: 11, 2
1 × 2 = 2
1,58,862: 1 + 5 + 8 + 8 + 6 + 2 = 30, so 3
= No. 2 and 3 are different, so there is a mistake
:::

The right product is 1,58,762. But take care: if the roots agree, the result *may* still be wrong. Two digits that changed places are not noticed, because the sum stays the same.

## Eleven walks on two legs

10 is one less than 11, 100 is one more than 99, 1,000 is one less than 1,001. So the digits take turns: +, −, +, −, beginning at the right.

::: Find the digit so that 5□38 is divisible by 11
? Begin at the right
8 − 3 + □ − 5 = □
It has to be 0 or 11
= The digit is 0, and 5,038 is 11 × 458
:::

## Divisible by two numbers at once

A number is divisible by 4 and by 6. Is it divisible by 24? Try 12. No! It is only sure for the **LCM**, and that is 12. For 24 you need two divisors that share nothing, such as 3 and 8.

| Test for | Use | Not |
| 6 | 2 and 3 | |
| 12 | 3 and 4 | 2 and 6 |
| 18 | 2 and 9 | 3 and 6 |
| 24 | 3 and 8 | 4 and 6 |

## Always, sometimes, never

This is how mathematicians play. A sentence is given, and you decide.

- *The sum of four consecutive numbers is divisible by 4.* 1 + 2 + 3 + 4 = 10. So not always. In fact **never**: n + (n + 1) + (n + 2) + (n + 3) = 4n + 6, and 6 leaves a remainder of 2.
- *The sum of three consecutive numbers is divisible by 3.* **Always**: 3n + 3.
- *If a number is divisible by 9, it is divisible by 3.* **Always**.
- *If a number is divisible by 3, it is divisible by 9.* **Sometimes**: 18 is, 12 is not.

One example is enough to destroy an “always”. A thousand examples are not enough to prove it. For that you need a letter.

## Letters in disguise

In cryptarithms each letter stands for a digit.

::: AB + 37 = 6A
? Which digits are A and B?
Try A = 2: 60 + 2 = 62, and 62 − 37 = 25
So AB is 25, and A is 2. It fits
= A = 2, B = 5
:::

Now make one yourself. Write down a correct addition with two or three numbers, and replace the digits by the letters of a name. Before you hand it over, test whether there is only **one** solution. That is the hard part, and it is the reason why good puzzles have an author.

## The number plate walk

On the way home, take the four digits of every number plate. Can you see within three seconds whether it is divisible by 3? By 4? By 11? Two players choose one divisor each, and whoever finds ten plates first wins. Is that fair? About every third plate is divisible by 3, but only every eleventh by 11. How many points should each be worth?
