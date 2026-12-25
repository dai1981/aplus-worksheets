## A snowflake with an endless edge

Begin with an equilateral triangle with sides of 1 m. In the middle third of every side, build a smaller triangle outwards. Do it again on every new side. And again.

!draw 420 170 ; p H+G 20,120 110,120 65,42 ; p H+G 160,120 190,120 205,146 220,120 250,120 235,94 250,68 220,68 205,42 190,68 160,68 175,94 ; t 65 158 "3 m" 14 ; t 205 164 "4 m" 14 ; > 270,94 330,94 O ; t 372 99 "5.33 m" 15 | The outline grows by a third each time

Each side is replaced by four pieces, every one a third as long. So at every step the length of the outline is multiplied by {4/3}: 3, 4, 5{1/3}, … It is a geometric sequence, and it grows beyond any limit. Yet the whole snowflake would fit into a circle drawn round the first triangle.

An endless line around a small area. Sequences do strange things, so it is worth knowing how to handle them.

## Which kind is it?

| Test | Kind | General term T_n |
| T_2 − T_1 = T_3 − T_2, and so on | arithmetic | a + (n − 1)d |
| T_2 ÷ T_1 = T_3 ÷ T_2, and so on | geometric | ar^(n − 1) |
| the differences grow by a fixed amount | quadratic | an^2 + bn + c |

Here a is the first term, d the common difference and r the common ratio. The first two formulae are in the booklet.

Why n − 1 and not n? For the first term you have not taken any step yet. To reach the 20th you have taken 19. **Counting posts instead of gaps** is the slip behind most wrong answers.

::: Two terms are given
? In an arithmetic sequence T_4 = 19 and T_10 = 43. Find a and d.
From the 4th to the 10th term there are 6 steps: 6d = 24, so d = 4
T_4 = a + 3d: 19 = a + 12
= a = 7 and d = 4
:::

## Adding them up

The story goes that a teacher told his class to add all the numbers from 1 to 100, and young Carl Gauss was finished in a moment. Pair the first with the last: 1 + 100, 2 + 99, 3 + 98. There are 50 pairs and each makes 101, so 5,050.

It works for every arithmetic series: number of terms × the average of first and last.

S_n = {n/2}(2a + (n − 1)d)

::: Rows of seats
? A theatre has 20 seats in the first row and 3 more in each row after that. There are 15 rows. How many seats are there?
Last row: 20 + 14 × 3 = 62
Average of first and last: 41
15 × 41
= 615 seats
:::

If you know S_n and want one term, subtract: T_n = S_n − S_(n−1). The sum of the first 10 terms take away the sum of the first 9 leaves the 10th.

## Geometric sums

For a geometric series, S_n = {a(1 − r^n)//1 − r}. Here is where it comes from. Write the sum, and under it the sum multiplied by r:

- S = a + ar + ar^2 + … + ar^(n−1)
- rS = ar + ar^2 + … + ar^(n−1) + ar^n

Subtract. Everything cancels except the first and the very last piece, so S(1 − r) = a − ar^n.

If r is between −1 and 1, then r^n shrinks away to nothing as n grows, and the sum closes in on {a//1 − r}. An infinite number of terms with a finite total!

::: A decimal that never ends
? Write 0.272727… as a fraction.
It is {27/100} + {27/10000} + …, so a = 0.27 and r = 0.01
a over 1 − r: 0.27 ÷ 0.99
= {3/11}
:::

## Quadratic patterns

If the first differences are 3, 5, 7, 9, they are not equal, but the **second** differences are all 2. Then T_n begins with n^2, because the number in front is half of the second difference.

::: Half the second difference
? Find T_n for 4, 9, 18, 31, …
First differences 5, 9, 13. Second differences 4, so T_n = 2n^2 + bn + c.
Take 2n^2, that is 2, 8, 18, 32, from the terms: 2, 1, 0, −1
What is left is 3 − n.
= T_n = 2n^2 − n + 3
:::

Check n = 4: 32 − 4 + 3 = 31. Good.

## Proof, on Paper 1

To prove that a sequence is arithmetic, show that T_(n+1) − T_n does not contain n. To prove that it is geometric, show that T_(n+1) ÷ T_n does not. Working out three terms and saying “it goes on like that” is not a proof.

## Check yourself

1. Is T_n = 5n − 2 arithmetic? Prove it.
2. After how many steps is the snowflake’s outline over 50 m long?
3. Find the sum to infinity of 12 + 6 + 3 + …

*Answers: 1. T_(n+1) − T_n is 5(n + 1) − 2 − (5n − 2) = 5, a constant, so yes. 2. 3 × (4/3)^n is over 50 for the first time when n is 10. 3. 24.*
