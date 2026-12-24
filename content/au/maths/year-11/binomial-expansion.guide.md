## A walk through the city

Melbourne's city centre has a grid of streets. You want to go from one corner to another, 4 blocks east and 2 blocks north, and you don't want to make any detours. How many ways are there?

You take 6 steps: E E E E N N in some order. So you only choose *which two* of the 6 steps go north. The number of ways to choose 2 out of 6 is written **⁶C₂**. It's 15.

Write at each corner how many ways lead there. You can only come from the west or the south, so you add those two. And what do you get? Pascal's triangle, lying on its side.

| | 0 E | 1 E | 2 E | 3 E | 4 E |
| **2 N** | 1 | 3 | 6 | 10 | **15** |
| **1 N** | 1 | 2 | 3 | 4 | 5 |
| **0 N** | 1 | 1 | 1 | 1 | 1 |

## Counting without a table

How many ways are there to choose 3 people out of 11? For the first there are 11 choices, then 10, then 9: 990. But this way you've counted each group several times: Ava, Ben, Kiri is the same group as Kiri, Ava, Ben. Three people can be arranged in 3 × 2 × 1 = 6 ways. So 990 ÷ 6 = 165.

**ⁿCᵣ = {n!//r!(n − r)!}** with n! = n × (n − 1) × … × 1

::: Without a calculator
? ⁸C₃
{8 × 7 × 6//3 × 2 × 1}
= 56
:::

Two shortcuts. ⁿCᵣ = ⁿCₙ₋ᵣ: whoever chooses 3 of 8 to go has also chosen 5 to stay. And 0! = 1, because there's exactly one way to choose nobody.

**Lotto.** In Powerball you choose 7 numbers out of 35 and another one out of 20. That's 6 724 520 × 20 = 134 490 400 possible tickets. Filling in one a second, day and night, would take you more than four years.

## What's that got to do with brackets?

(a + b)^4 = (a + b)(a + b)(a + b)(a + b). When you expand it, you take *one* letter out of every bracket. How often do you get a^2b^2? As often as you can choose b from two of the four brackets: ⁴C₂ = 6. That's all there is to it.

(a + b)^4 = 1a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + 1b^4

- The exponents always add up to 4.
- a goes down, b goes up.
- The numbers are a row of Pascal's triangle.

And why do you *add* neighbours in the triangle? Choose 3 out of 11 people, one of whom is Kiri. Either she's in it (then choose 2 out of the other 10), or she isn't (choose 3 out of 10). So ¹¹C₃ = ¹⁰C₂ + ¹⁰C₃. Check: 45 + 120 = 165. Right!

## Brackets around everything

::: With numbers
? Expand (2x − 3)^4.
a = 2x, b = −3, and the numbers 1, 4, 6, 4, 1
(2x)^4 = 16x^4
4 × (2x)^3 × (−3) = 4 × 8x^3 × (−3) = −96x^3
6 × (2x)^2 × 9 = 216x^2
4 × 2x × (−27) = −216x
(−3)^4 = 81
= 16x^4 − 96x^3 + 216x^2 − 216x + 81
:::

The most common mistake: 2x^3 instead of (2x)^3 = 8x^3. Always write the brackets first, and only then work them out. With a minus, the signs alternate.

**A check that always works:** put x = 1 into it. On the left (2 − 3)^4 = 1. On the right 16 − 96 + 216 − 216 + 81 = 1. 

## Only one term, please

Nobody expands (x + 2)^10 to find just one number.

::: The coefficient of x^3
? Find the coefficient of x^3 in (x + 2)^10.
x^3 needs 3 brackets with x and 7 with 2.
¹⁰C₃ × 2^7 = 120 × 128
= 15 360
:::

::: The term without x
? Find the constant term in (x + {2//x})^6.
General term: ⁶Cᵣ × x^(6−r) × {2^r//x^r}
The exponent of x is 6 − 2r. It should be 0, so r = 3.
⁶C₃ × 2^3 = 20 × 8
= 160
:::

::: Two brackets
? Find the coefficient of x^2 in (1 + 3x)(1 + 2x)^5.
In (1 + 2x)^5: x has 5 × 2 = 10, and x^2 has 10 × 4 = 40.
1 × 40 + 3 × 10
= 70
:::

## In your head

1.02^5 = (1 + 0.02)^5 = 1 + 5 × 0.02 + 10 × 0.0004 + … = 1.104 plus almost nothing. The calculator says 1.10408. So: after 5 years at 2% you've got 10.4% more, and you know it without a calculator. The *extra* 0.4% is the interest on the interest.

## Hidden in the triangle

- The rows add up to 1, 2, 4, 8, 16, … Put a = b = 1 into (a + b)^n, and you've got 2^n. That's also why a set of 5 things has 32 subsets.
- Take the numbers with alternating signs: 1 − 4 + 6 − 4 + 1 = 0. Why? (a = 1, b = −1.)
- 11^2 = 121, 11^3 = 1331, 11^4 = 14 641. What happens with 11^5?
- Colour all the odd numbers in the first 16 rows. You'll recognise the pattern.

In Europe the triangle's named after Blaise Pascal (1654). But it was known in Persia, India and China many centuries earlier.

## Heads and tails

Toss a coin 6 times. Of the 64 sequences ⁶C₂ = 15 have exactly two heads. So the probability is {15/64}, about 23%. You'll meet this again in Year 12 as the *binomial distribution*. Now you know where the name comes from.

## For parents and carers

Next time you order pizza: the shop has 10 toppings, and you may choose 3. How many different pizzas are there? (120.) And how many altogether, if you're allowed any number of toppings, from none to all 10? (1024.) Restaurants like to advertise with such numbers, and now somebody at your table can check them.
