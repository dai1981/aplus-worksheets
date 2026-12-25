## The insects that can count

In North America there are insects called cicadas that live under the ground for years. Then, all in the same summer, they come out. Some kinds do that every **13** years and others every **17** years. Both of those are prime numbers. An accident?

Suppose some enemy has good years every 4 years. If the cicadas came every 12 years, they would meet it *every time*. If they come every 13 years, they meet it only every 52 years.

::: When do the two kinds come out together?
? 13 and 17 are different primes. They share no factor, so the lowest common multiple is simply
13 × 17
= 221 years
:::

Many biologists think this is the reason. Prime numbers are good for hiding.

## The recipe of a number

Keep dividing by primes, starting with the smallest.

::: 360
? 360 ÷ 2 = 180, ÷ 2 = 90, ÷ 2 = 45
45 ÷ 3 = 15, ÷ 3 = 5
5 is prime.
2 × 2 × 2 × 3 × 3 × 5
= 2^3 × 3^2 × 5
:::

The small number tells you how many times. 2^3 is 8, not 6.

1 is not a prime. If it were, you could write 2 × 3 and 1 × 2 × 3 and 1 × 1 × 2 × 3, and there would be no end to the recipes for 6.

## Two circles that overlap

Put the primes of both numbers into two circles. What they share goes into the middle.

!draw 480 220 ; o 185 105 95 none+#006633 3 ; o 295 105 95 none+#d98a1f 3 ; t 60 40 "36" 20 #006633 ; t 420 40 "120" 20 #d98a1f ; t 130 112 "3" 26 #006633 ; t 240 82 "2" 26 ; t 240 114 "2" 26 ; t 240 146 "3" 26 ; t 345 92 "2" 26 #d98a1f ; t 345 130 "5" 26 #d98a1f | 36 = 2 × 2 × 3 × 3 and 120 = 2 × 2 × 2 × 3 × 5.

::: Read it off
? HCF: only the middle. 2 × 2 × 3
= 12
? LCM: everything you can see, once. 3 × 2 × 2 × 3 × 2 × 5
= 360
:::

Why does it work? The HCF must fit into both, so it may use only what both have. The LCM must have enough for both, but nothing twice that is not needed.

## Which one do I need?

::: Cups and plates
? Plates come in packs of 10, cups in packs of 12. I want the same number of both.
Numbers of plates: 10, 20, 30 … I need a *multiple*.
= LCM 60: 6 packs of plates and 5 packs of cups
:::

::: Planting a bed
? 54 tulips and 36 daffodils, all rows the same, and as many rows as possible
The rows are a *factor*.
= HCF 18: each row has 3 tulips and 2 daffodils
:::

## Tests that save time

| By | Test | 4,518 |
| 2 | last digit even | yes |
| 3 | digits add up to a multiple of 3 | 18, yes |
| 4 | last two digits | 18, no |
| 5 | ends in 0 or 5 | no |
| 6 | passes 2 *and* 3 | yes |
| 9 | digits add up to a multiple of 9 | 18, yes |

## Primes keep your secrets

Multiply two primes, 47 × 61 = 2,867. That was easy. Now go backwards: which two primes make 3,053? That is much more work! *43 × 71.* Computers have the same trouble when the primes have hundreds of digits. This is why a padlock sign can protect a message on the internet.

## A question that is still open

Take any even number above 2. Can you write it as two primes added together? 10 = 3 + 7, 24 = 11 + 13, 50 = 19 + 31. It has always worked so far. Nobody in the world knows if it works for *all* of them. Try 100. *3 + 97, 11 + 89, 17 + 83 …*

## For the grown-up

Prime factors and index notation link 6th Class to First Year. The circle picture is much better than a rule like "take the lowest powers". Let your child explain with the picture why the HCF can never be bigger than the smaller number.
