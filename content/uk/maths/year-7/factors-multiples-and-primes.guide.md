## Every number has a fingerprint

Start with 60. One person splits it into 6 × 10, another into 4 × 15, another into 2 × 30. They keep splitting until only primes are left. Everyone ends with the **same** primes: 2, 2, 3, 5.

!draw 440 210 ; - 100,40 60,85 K 2 ; - 100,40 140,85 K 2 ; - 60,100 27,145 K 2 ; - 60,100 79,145 K 2 ; - 140,100 121,145 K 2 ; - 140,100 173,145 K 2 ; o 100 32 18 F+O ; o 60 92 18 I+K ; o 140 92 18 I+K ; o 27 155 17 H+G ; o 79 155 17 H+G ; o 121 155 17 H+G ; o 173 155 17 H+G ; t 100 38 "60" 15 ; t 60 98 "6" 15 ; t 140 98 "10" 15 ; t 27 160 "2" 15 ; t 79 160 "3" 15 ; t 121 160 "2" 15 ; t 173 160 "5" 15 ; - 330,40 280,85 K 2 ; - 330,40 370,85 K 2 ; - 280,100 247,145 K 2 ; - 280,100 299,145 K 2 ; - 370,100 341,145 K 2 ; - 370,100 393,145 K 2 ; o 330 32 18 F+O ; o 280 92 18 I+K ; o 370 92 18 I+K ; o 247 155 17 H+G ; o 299 155 17 H+G ; o 341 155 17 H+G ; o 393 155 17 H+G ; t 330 38 "60" 15 ; t 280 98 "4" 15 ; t 370 98 "15" 15 ; t 247 160 "2" 15 ; t 299 160 "2" 15 ; t 341 160 "3" 15 ; t 393 160 "5" 15 ; t 220 198 "both: 2 × 2 × 3 × 5" 16 G | Two different trees, the same fruit.

No other number has exactly this set. It is like a fingerprint. Mathematicians call it the *unique factorisation* of a number, and it is one of the most important facts in all of maths.

This is also why 1 is not a prime. If it were, 60 could be 2 × 2 × 3 × 5 × 1, or × 1 × 1... and the fingerprint would not be unique any more!

## Leave it in pieces

Suppose you are told that n = 2^3 × 3 × 7. Do **not** multiply it out! You can answer all these straight away:

- Is 6 a factor? Yes: there is a 2 and a 3.
- Is 9 a factor? No: there is only one 3.
- Is 28 a factor? 28 = 2 × 2 × 7. Yes.
- Is it a multiple of 5? No.
- What is n ÷ 12? Take out 2 × 2 × 3. That leaves 2 × 7 = 14.

::: Without multiplying
? Is 2^2 × 5 × 11 a multiple of 22?
22 = 2 × 11. Both are there.
= Yes, 10 times 22
:::

## HCF and LCM with a Venn diagram

Take 84 and 90.

84 = 2 × 2 × 3 × 7 and 90 = 2 × 3 × 3 × 5

!draw 430 200 ; e 155 100 125 80 H- ; e 265 100 125 80 L- ; c G 2.5 "M30 100A125 80 0 1 0 280 100A125 80 0 1 0 30 100" ; c B 2.5 "M140 100A125 80 0 1 0 390 100A125 80 0 1 0 140 100" ; t 60 22 "84" 18 G ; t 360 22 "90" 18 B ; t 85 90 "2" 20 ; t 85 125 "7" 20 ; t 210 90 "2" 20 R ; t 210 125 "3" 20 R ; t 335 90 "3" 20 ; t 335 125 "5" 20 | What they share goes in the middle: one 2 and one 3.

- **HCF** = the middle: 2 × 3 = **6**
- **LCM** = everything you can see: 2 × 7 × 2 × 3 × 3 × 5 = **1,260**

Now multiply them: 6 × 1,260 = 7,560. And 84 × 90 = 7,560. The same! That always happens with two numbers, so it is a good check.

::: No calculator needed
? The HCF of two numbers is 4 and the LCM is 60. One of them is 12. What is the other?
4 × 60 = 240
240 ÷ 12
= 20
:::

## Squares and cubes show themselves

36 = 2^2 × 3^2. All the powers are even, so it is a square number. 216 = 2^3 × 3^3. All of them are multiples of 3, so it is a cube.

::: Make it a square
? 180 = 2^2 × 3^2 × 5. What is the smallest number you can multiply it by to make a square?
The 5 has no partner.
= 5. (900 = 30 × 30)
:::

GCSE examiners adore this question. You can do it now.

## How many factors?

You can count them without listing. For 72 = 2^3 × 3^2: take each power, add 1, and multiply. (3 + 1) × (2 + 1) = **12** factors.

Why? You can use 0, 1, 2 or 3 of the twos (4 choices), and 0, 1 or 2 of the threes (3 choices).

## Is it prime? How far do you test?

To test 211, try only primes, and only up to its square root. 15 × 15 = 225 is already too big. So test 2, 3, 5, 7, 11 and 13. None of them goes in. 211 **is** prime.

If there were a factor above 15, it would have a partner below 15, and you would have found it.

## Primes keep your messages safe

Multiplying two primes is easy. 59 × 71 = 4,189. But if I give you 4,189 and ask for the two primes, that takes much longer. With primes of 300 digits, even the fastest computers would need longer than the age of the universe. That is what protects a bank payment on your phone.

There is no largest prime. Euclid proved it over 2,000 years ago. The record holders today have millions of digits.

## Three to think about

1. Can the LCM of two numbers be equal to one of them? When?
2. Can two different numbers have an HCF of 1 if neither is prime?
3. What is special about 2 × 3 × 5 × 7 = 210 among the numbers up to 210?

*(1: Yes, if one is a multiple of the other. 2: Yes: 8 and 9. 3: It is the smallest number with four different prime factors.)*
