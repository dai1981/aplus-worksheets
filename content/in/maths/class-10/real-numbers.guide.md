## Every 48 years the hills go hungry

In Mizoram a kind of bamboo flowers about once in 48 years. All the plants do it together, rats feast on the seeds, multiply, and then turn to the rice fields. People call it *mautam*. Suppose a great forest survey is held every 30 years, and this time it falls in a year of flowering. When will both happen together again? This is a question about an **LCM**, and to answer it we take the numbers apart.

- 48 = 2^4 × 3
- 30 = 2 × 3 × 5

The LCM needs every prime with its greatest power: 2^4 × 3 × 5 = 240. After 240 years they meet again.

The **Fundamental Theorem of Arithmetic** says that there is only one way to take a number apart into primes. You may begin with 48 = 6 × 8 or with 48 = 4 × 12, and in the end the same primes are lying on the table. It sounds natural, but everything in this chapter rests on it.

## HCF or LCM? Read the story

| The story asks for | You need |
| cutting, sharing, packing into equal groups, the largest size | HCF |
| meeting again, happening together, the smallest number that both divide | LCM |

::: Tiles for a courtyard
? A courtyard is 3 m 36 cm long and 1 m 80 cm wide. Which is the largest square tile that fits without cutting?
336 = 2⁴ × 3 × 7 and 180 = 2² × 3² × 5
Common primes with the smaller power: 2² × 3
= 12 cm
:::

Check with the product: the LCM is 2^4 × 3^2 × 5 × 7 = 5,040, and 12 × 5,040 = 60,480. That is also 336 × 180. This check works for **two** numbers. For 2, 4 and 6 it would fail: their HCF is 2 and their LCM 12, which makes 24, but the product is 48.

## How to answer “Explain why it is composite”

A favourite of the board: is 7 × 11 × 13 + 13 a prime? Do not calculate. Look for something **common**.

- 13 is in both parts: 13 × (7 × 11 + 1) = 13 × 78

Two factors, both larger than 1, so the number is composite. And can 15ⁿ end in 0? For that it would need a 2 among its primes. 15 has only 3 and 5, and there is no second way to factorise, so it never can. Name the theorem in your answer. It carries a mark.

## √2 is not a fraction

The proof is over two thousand years old. It uses a small helper: *if a prime p divides a², then p divides a*. Why? The primes of a² are the primes of a, each one twice. No new prime can appear.

::: Prove that √2 is irrational
? Proof by contradiction
Suppose √2 = a/b, where a and b have no common factor
Then a² = 2b², so 2 divides a², and by the helper 2 divides a
Write a = 2c. Then 4c² = 2b², so b² = 2c², and 2 divides b too
So 2 divides both a and b. But they had no common factor
= The assumption was wrong. √2 is irrational
:::

Read the proof once only for its **shape**: assume the opposite, reach something impossible, give up the assumption. For √3 and √5 you change the number, and nothing else.

What goes wrong if you try it with √4? You get a² = 4b², so 2 divides a, a = 2c and c² = b². No contradiction at all. The proof is honest: it only works where it should.

## The second kind of question

::: Show that 3 + 2√5 is irrational
? You may use that √5 is irrational
Suppose 3 + 2√5 = r, a rational number
Then √5 = (r − 3)/2
On the right stands a rational number, on the left an irrational one
= Contradiction, so 3 + 2√5 is irrational
:::

One sentence is often missing: *(r − 3)/2 is rational because r is rational*. Without it the last step hangs in the air.

Careful with sums: √2 + √3 is irrational, but √2 + (3 − √2) is 3. Two irrational numbers can make a rational one.

## The last ten minutes before the test

1. Break 1,260 into primes with a factor tree.
2. Without calculating: how many zeros has 2^5 × 3 × 5^3 at the end?
3. Write the proof for √5 from memory and then compare line by line.

For number 2, each zero needs a pair of 2 and 5. There are three fives, so three zeros. The number is 12,000.
