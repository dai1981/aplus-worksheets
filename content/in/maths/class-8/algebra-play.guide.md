## Your birthday, please

Ask someone to do this secretly. Take the number of your birth month. Multiply by 5, add 6, multiply by 4, add 9, multiply by 5, and add the day of your birthday. Then ask for the result.

Somebody says 971. You take away 165 in your head and get 806: the **6th of August**.

It looks like magic, and it is a single line of algebra. With m for the month and d for the day:

- 5m, then 5m + 6, then 20m + 24
- 20m + 33, then 100m + 165, then 100m + 165 + d

Take off 165, and what remains is 100m + d. The month sits in the hundreds and the day in the last two places. The rest is a coat to hide it.

## See through a trick

With numbers you see *that* it works. With a letter you see *why*, for all numbers together.

| Say it | One example | With a letter |
| think of a number | 7 | x |
| multiply by 4 | 28 | 4x |
| add 12 | 40 | 4x + 12 |
| divide by 4 | 10 | x + 3 |
| take away your number | 3 | 3 |

The x disappears, so the last number is the same for everyone. If you want to make a trick yourself, start from the end. You want the result to be 9? Then you have to add 36 before dividing by 4.

A second kind of trick leaves the number standing: x × 2, + 10, × 5, − 50 is just 10x. Drop the zero, and you know what your friend had in mind.

## Pyramids that count the middle twice

Every brick is the sum of the two bricks below it.

!draw 300 150 ; r 110 15 80 34 Y 0 ; r 70 55 80 34 L 0 ; r 150 55 80 34 L 0 ; r 30 95 80 34 H 0 ; r 110 95 80 34 H 0 ; r 190 95 80 34 H 0 ; t 70 117 "a" 15 K ; t 150 117 "b" 15 K ; t 230 117 "c" 15 K ; t 110 77 "a + b" 14 K ; t 190 77 "b + c" 14 K ; t 150 37 "a + 2b + c" 13 K | The middle brick reaches the top by two ways

::: The missing middle
? The bottom row is 4, □, 7 and the top is 25
4 + 2 × □ + 7 = 25
2 × □ = 14
= 7
:::

If you want the top to be as large as possible, put the **largest** number in the middle. With four bricks at the bottom, the top is a + 3b + 3c + d. The numbers 1, 3, 3, 1 have been known in India for more than two thousand years. They belong to Pingala’s *Meru Prastara*, the mountain of numbers.

## Any block in the calendar

Put a square of four over a month. If the first date is n, then n + 1 is next to it, and below them are n + 7 and n + 8. The sum is 4n + 16, which is 4(n + 4).

::: Find the block
? Four dates add up to 88
88 ÷ 4 = 22, and 22 − 4 = 18
= 18, 19, 25 and 26
:::

For a block of nine it is even neater. The sum is nine times the date **in the middle**. The dates around it cancel out in pairs: one less and one more, seven less and seven more.

## Digits are not letters in a row

If a two-digit number has the digits a and b, it is not ab. It is **10a + b**, because a stands for tens.

- Add the reversed number: 10a + b + 10b + a = 11a + 11b. Always a multiple of 11.
- Subtract it: 9a − 9b. Always a multiple of 9.
- With three digits, abc less cba: 99a − 99c. Always a multiple of 99.

::: Six digits at once
? Write a three-digit number twice: 352352
That is 352 × 1,000 + 352 = 352 × 1,001
1,001 = 7 × 11 × 13
= So it is divisible by 7, by 11 and by 13
:::

## The largest product

You have the digits 2, 3 and 5 for □□ × □. Try it out: 32 × 5 = 160, 52 × 3 = 156, 53 × 2 = 106. The largest digit wants to stand **alone**. Is that always so? Let the digits be p, q, r, from large to small.

- p alone: (10q + r) × p = 10pq + pr
- q alone: (10p + r) × q = 10pq + qr

The first part is equal. And pr is larger than qr, because p is larger than q. No more trying is needed, for these digits or any others.

## Perform it

Learn the birthday trick by heart, and show it to somebody at home. Then invent your own version with other numbers, so that at the end you have to take off 200 instead of 165. You will have to work backwards from 100m + 200 + d. If the trick fails, one of you has made a slip in the arithmetic, and now you know how to find out who.
