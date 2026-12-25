## Sort all the numbers with tiles

Take a number of square tiles and make rectangles.

- **Only one long row** possible? *Prime.* (7: only 1 × 7)
- **More than one** rectangle? *Composite.* (12: 1 × 12, 2 × 6, 3 × 4)
- One of them is a **square**? *Square number.* (16: 4 × 4)

And 1? One tile. It's a square, but it's neither prime nor composite. It has only one factor. Prime numbers need exactly **two**.

## The sieve of Eratosthenes

Over 2000 years ago a Greek librarian had an idea. Don't look for the primes. Cross out everything that isn't one!

1. Write down the numbers from 2 to 100.
2. Circle 2. Cross out all the other multiples of 2.
3. Circle the next number that's left: 3. Cross out its multiples.
4. Then 5, then 7.
5. Stop. Everything that's left is prime.

!square 1 100 2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97 | The 25 primes up to 100

Why may you stop after 7? A number up to 100 that isn't prime has a factor that's no bigger than 10. Otherwise both factors would be more than 10, and the product more than 100. And the primes up to 10 are 2, 3, 5 and 7.

This is an **algorithm**: clear steps, one after another, with a rule for when to stop. A computer does it exactly like that.

## Is 91 prime?

It looks like it. Test: 2 no, 3 no (9 + 1 = 10), 5 no, 7 … 7 × 13 = 91. **Composite!** It's the most famous impostor. Its friends: 51 = 3 × 17, 57 = 3 × 19, 87 = 3 × 29.

*Odd* isn't the same as *prime*. 9, 15, 21, 25, 27 … most odd numbers aren't.

## Divisibility rules

| By | Rule | 4725? |
| 2 | last digit even | no |
| 3 | sum of the digits in the 3s | 18: yes |
| 5 | ends in 0 or 5 | yes |
| 9 | sum of the digits in the 9s | 18: yes |
| 10 | ends in 0 | no |

Why does the 9 rule work? 100 = 99 + 1, and 10 = 9 + 1. From every hundred and every ten one is left over when you divide by 9. So only the digits remain.

## Squares and cubes

7 × 7 is written 7^2 and is 49. 7^2 isn't 14! The exponent says how *often* the number is there as a factor.

| n | 1 | 2 | 3 | 4 | 5 |
| n^2 | 1 | 4 | 9 | 16 | 25 |
| n^3 | 1 | 8 | 27 | 64 | 125 |

n^2 is a square, and n^3 is a cube made of little cubes. 64 is both: 8^2 and 4^3!

Back again is the **square root**: √81 = 9. √70 lies between 8 and 9, because 64 < 70 < 81.

!cubes 2x2x2 3x3x3 4x4x4 | 8, 27 and 64

## Take apart, and you know everything

::: 84 as a product of primes
? 84 = 2 × 42 = 2 × 2 × 21 = 2 × 2 × 3 × 7
= 2^2 × 3 × 7
:::

::: HCF of 84 and 60
? 84 = 2 × 2 × 3 × 7
60 = 2 × 2 × 3 × 5
In both: 2 × 2 × 3
= 12
:::

And the LCM of small numbers: 8 and 6. Multiples of 8: 8, 16, 24. 24 fits 6 as well. LCM = **24**.

## Why the bank needs primes

Multiply two primes: 61 × 53 = 3233. Easy. Now backwards: which two primes make 3233? That takes much longer. With primes of several hundred digits even the biggest computers don't manage it. That's what protects your messages and bank cards.

## Unsolved

Goldbach, 1742: *Every even number from 4 on is the sum of two primes.* 10 = 3 + 7, 28 = 5 + 23, 100 = 3 + 97. It has been tested up to a gigantic number, and it's always right. But nobody has been able to **prove** it. Would you like to?

## Try these

1. Is 119 prime?
2. 90 as a product of primes
3. HCF of 36 and 48
4. Write 48 as the sum of two primes.

*Answers: no, 7 × 17. 2 × 3^2 × 5. 12. For example 5 + 43 or 19 + 29.*

## For families

Is your age prime this year? When will it be the next time? When was the last year in which everybody in the family had a composite age? These are questions with a paper-and-pencil answer, and a sieve on the kitchen table is a good start.
