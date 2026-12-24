## Don't memorise the laws. Count.

Each index law is just counting factors. When you forget which one to use, write a small example out in full.

- 2^3 × 2^4 = (2 × 2 × 2) × (2 × 2 × 2 × 2). Seven 2s: **2^7**.
- 5^6 ÷ 5^2: six 5s on top, two underneath. Two pairs cancel and four are left: **5^4**.
- (3^2)^4 means 3^2 × 3^2 × 3^2 × 3^2. Four lots of two: **3^8**.

| Law | In letters |
| multiply: add the exponents | a^m × a^n = a^(m+n) |
| divide: subtract them | a^m ÷ a^n = a^(m−n) |
| power of a power: multiply them | (a^m)^n = a^(mn) |

The base never changes. 3^4 × 3^2 isn't 9^6. You've still only got 3s, just more of them.

## Same base, or it doesn't work

2^3 × 5^4 can't be squeezed into one power. Leave it, or work it out: 8 × 625 = 5000.

And the laws are about × and ÷. They say nothing about adding.

::: A tempting mistake
? Is 2^3 + 2^4 the same as 2^7?
8 + 16 = 24
2^7 = 128
= No
:::

Sometimes you can *make* the bases equal.

::: Hidden twos
? Write 4^3 × 8 as a power of 2.
4 = 2^2, so 4^3 = 2^6
8 = 2^3
2^6 × 2^3
= 2^9 (that's 512; and 64 × 8 = 512)
:::

## Why is anything to the power of 0 equal to 1?

"Multiply 5 by itself zero times" sounds as if it should give 0. Follow the pattern instead:

| Power | Value |
| 5^3 | 125 |
| 5^2 | 25 |
| 5^1 | 5 |
| 5^0 | ? |

Each step down divides by 5. After 5 comes 5 ÷ 5 = **1**.

The division law agrees. 5^4 ÷ 5^4 is 5^(4−4), which is 5^0. But anything divided by itself is 1. So 5^0 has to be 1, or the law would break.

It works for every base except 0. And watch what the zero belongs to: 7 × 3^0 = 7 × 1 = 7, but (7 × 3)^0 = 1.

## Several steps

::: Tidy up
? Simplify {7^5 × 7^4//(7^3)^2}.
Top: 7^9
Bottom: 7^6
7^9 ÷ 7^6 = 7^3
= 7^3 = 343
:::

Do the top completely, then the bottom completely, and divide at the end.

::: Two bases at once
? Simplify 2^6 × 3^5 × 2^2 ÷ 3^3.
2s: 6 + 2 = 8
3s: 5 − 3 = 2
= 2^8 × 3^2
:::

::: Find the missing exponent
? 3^n × 3^4 = 3^11. And 5^12 ÷ 5^k = 5^9.
n + 4 = 11, so n = 7
12 − k = 9, so k = 3
= n = 7, k = 3
:::

## Mental arithmetic with powers

A 1 without a number on top counts too: 6 = 6^1. So 6^4 × 6 = 6^5. Forgetting that hidden 1 is one of the most common slips.

Pair up 2s and 5s to make tens:

::: No calculator
? 2^5 × 5^4
2^4 × 5^4 × 2 = (2 × 5)^4 × 2 = 10^4 × 2
= 20 000
:::

## How fast is doubling?

2^10 = 1024, which is close to 1000. That gives you a quick way to picture large powers of 2:

- 2^10 ≈ a thousand
- 2^20 ≈ a million
- 2^30 ≈ a billion

Fold a sheet of paper 0.1 mm thick in half ten times (if you could) and it would be 1024 layers, about 10 cm. After 20 folds: about 100 metres. After 30: more than 100 *kilometres*, higher than any plane flies.

::: The rice story
? One grain of rice goes on the first square of a chessboard, 2 on the second, 4 on the third, and so on. How many are on the 21st square?
Square 1 has 2^0, square 2 has 2^1, so square 21 has 2^20.
= 2^20 = 1 048 576 grains
:::

Notice that the exponent is always one less than the number of the square. And notice the 2^0 on the first one: it had better be 1!

## Powers in your phone

Computers count in 2s because a switch is either on or off. With 8 switches (one *byte*) there are 2^8 = 256 patterns. That's why screen colours are given as values from 0 to 255 for red, green and blue. Altogether that's 2^8 × 2^8 × 2^8 = 2^24, nearly 17 million colours.

## Try this

Find the last digit of 2^100 without a calculator. Start with 2, 4, 8, 16, 32, 64 … and look only at the last digits. How long is the cycle? Where does 100 land in it? Then try 3^50 and 7^2027.

## For parents and carers

When your child asks, "Do I add or multiply here?", don't tell them. Say, "Try it with 2^2 and 2^3 written out." It takes half a minute, and it's a habit that will still work in Year 12 when the exponents are fractions.
