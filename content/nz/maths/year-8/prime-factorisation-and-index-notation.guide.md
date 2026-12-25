## The DNA of a number

Every whole number from 2 on is either prime, or can be built out of primes. And here's the amazing thing: there's only **one** way. It doesn't matter where you start.

!flow 360 ; 36 × 10 ; 6 × 6 × 2 × 5 ; 2³ × 3² × 5 | Split until only primes are left. 6 is 2 × 3.

Somebody else starts with 360 = 4 × 90 or 8 × 45. At the end it's the same: three 2s, two 3s, one 5. Like a fingerprint.

That's also the reason why 1 isn't allowed to be a prime number. Otherwise you could write 1 × 1 × 1 × … in front as often as you liked, and nothing would be unique any more.

## Indices: count the factors

2^3 × 3^2 × 5. The little number says how often. 5^1 is just 5. And 2^3 is 8, not 6.

What happens if you multiply? 2^3 × 2^4 = (2 × 2 × 2) × (2 × 2 × 2 × 2) = 2^7. You **add** the indices, because you count all the factors together. If you know why, you don't need to learn the rule.

And below zero? Look at the powers of ten:

| 10^3 | 10^2 | 10^1 | 10^0 | 10^−1 | 10^−2 |
| 1000 | 100 | 10 | 1 | 0.1 | 0.01 |

With every step to the right, ÷ 10. So 10^0 has to be 1, and 10^−2 is a hundredth. Negative index doesn't mean negative number!

## A ladder instead of a tree

If trees get too messy for you, divide by the smallest prime, again and again:

| Number | What you do |
| 504 | ÷ 2 |
| 252 | ÷ 2 |
| 126 | ÷ 2 |
| 63 | ÷ 3 |
| 21 | ÷ 3 |
| 7 | ÷ 7 |
| 1 | finished |

504 = 2^3 × 3^2 × 7.

## HCF and LCM at a glance

::: 504 and 360
? 504 = 2^3 × 3^2 × 7
360 = 2^3 × 3^2 × 5
Common: 2^3 × 3^2
= HCF 72
:::

For the LCM take *everything that occurs*, each with its highest power: 2^3 × 3^2 × 5 × 7 = 2520.

2520 is a famous number, by the way. It's the smallest that can be divided by 1, 2, 3, 4, 5, 6, 7, 8, 9 **and** 10. Can you see why? Which primes and powers do the numbers from 1 to 10 need?

Test: HCF × LCM = 72 × 2520 = 181 440 = 504 × 360. That's always so.

## Read off properties

From 2^4 × 3^2 × 5^2 you can see without calculating:

- divisible by 10? There's a 2 and a 5: yes.
- divisible by 7? No 7: no.
- a square number? All the indices are even: **yes**. The root is 2^2 × 3 × 5 = 60.
- How many zeros at the end? Every zero needs a 2 *and* a 5. There are two 5s: two zeros. (It's 3600.)

How many zeros does 1 × 2 × 3 × … × 20 have at the end? Count the 5s: in 5, 10, 15 and 20. Four. You don't have to write down the number at all.

## Tests from 2 to 11

| By | Test |
| 4 | the last two digits |
| 6 | by 2 and by 3 |
| 7 | no nice one: just try |
| 8 | the last three digits |
| 11 | alternating plus and minus: 5 8 3 0: 5 − 8 + 3 − 0 = 0. Yes! |

Why isn't it enough for 12 to test 2 and 6? 18 can be divided by 2 and by 6, but not by 12. The two tests must have nothing in common: 3 and 4.

## Cicadas do it too

In North America there are cicadas that live underground and only come up every 13 or 17 years. Both are primes! If an enemy appears every 2, 3, 4 or 6 years, then it hardly ever meets a 17-year cicada: only every 34, 51, 68 or 102 years. A 12-year cicada would meet all of them every time. Many biologists think that's no accident.

## Try these

1. 96 as a product of primes
2. HCF and LCM of 45 and 60
3. Is 2^3 × 5^2 a square number?
4. 3 to which power is 3^2 × 3^3?

*Answers: 2^5 × 3. 15 and 180. No, the 3 is odd. 5.*

## For families

Factor the numbers around you: house number, years, licence plate. Whose is prime? 2027 is a prime number, 2026 = 2 × 1013. Your child can check that: it's enough to test primes up to 45. "Why only up to 45?" is an excellent question.
