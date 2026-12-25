## Your ancestors

You have 2 parents, 4 grandparents and 8 great-grandparents. Every step back doubles the number: 2, 4, 8, 16 … Go back 10 generations, about 300 years, and there are 2^10 = 1,024 people. Go back 30 generations and it would be

2^30 = 1,073,741,824 people.

But 900 years ago there were nowhere near a billion people on Earth! What went wrong? *Nothing with the maths. The same people appear in your family tree again and again. We are all cousins.*

The sequence 2, 4, 8, 16 grows by *multiplying*. That is something quite different from adding.

| | Arithmetic | Geometric |
| Step | add the same number, d | multiply by the same number, r |
| Example | 20, 23, 26, 29 | 3, 6, 12, 24 |
| Find the step | take away the term before | divide by the term before |
| Graph | dots on a straight line | dots that curve upwards |

In your course the first sort is called a **linear** pattern, and the second one **exponential**.

## Seats in a theatre

There are 20 seats in the first row, and each row has 3 more than the one in front of it.

::: Row n
? T_n = 20 + 3 + 3 + … How many threes? In row 1 none, in row 2 one, in row n: n − 1
T_n = 20 + 3(n − 1)
= T_n = 3n + 17
? Row 25
75 + 17
= 92 seats
:::

It is **n − 1** and not n, because you begin to add after the first row.

::: Which row has 80 seats?
? 3n + 17 = 80
3n = 63
= Row 21. If n had not been a whole number, no row would have 80.
:::

## A ball that bounces

A ball is dropped from 2 m. Each time it comes back to 75% of the height.

| Bounce | 1 | 2 | 3 | 4 |
| Height (m) | 1.5 | 1.125 | 0.84 | 0.63 |

::: Bounce n
? Start at 2 and multiply by 0.75, n times
= height = 2 × 0.75^n
:::

Does it ever stop? In the formula it does not: there is always {3/4} of something left. In your kitchen it does, after a dozen bounces or so.

## The third sort

Look at 2, 6, 12, 20, 30. The steps are 4, 6, 8, 10. Not the same! But the steps *of the steps* are: always 2.

| 2 | 6 | 12 | 20 | 30 |
| | +4 | +6 | +8 | +10 |
| | | +2 | +2 | +2 |

If the **second difference** is always the same, the pattern is **quadratic**: there is an n^2 in it. Here T_n = n^2 + n = n(n + 1). Check: 1 × 2, 2 × 3, 3 × 4.

::: Find the n² part
? Second difference 2 means 1n². Second difference 6 means 3n². Always half.
5, 14, 29, 50: steps 9, 15, 21, then 6 and 6
So 3n^2: 3, 12, 27, 48. Ours is always 2 more.
= T_n = 3n^2 + 2
:::

## What sort is it?

1. Subtract neighbours. All the same? *Linear.*
2. If not, subtract again. All the same now? *Quadratic.*
3. If not, divide neighbours. All the same? *Exponential.*

::: Try it
? 4, 12, 36, 108
Steps: 8, 24, 72. Second steps: 16, 48. Divide: 3, 3, 3
= Exponential. T_n = 4 × 3^(n − 1)
:::

## Which job would you take?

Job A pays €100 for the first day and €50 more each day. Job B pays 1 cent on the first day, and then it doubles. For ten days? *A: €3,250 altogether, and B: €10.23.* For thirty days? *A: €24,750. B: more than 10 million euro!* Exponential growth is slow at first. That is what makes it so dangerous when it is about debts or viruses.

## Check yourself

1. The 40th term of 7, 11, 15 …? *4n + 3, so 163*
2. The missing term: 3, ☐, 75, 375 *15*
3. Is 100 in the sequence 6n − 2? *Yes, for n = 17*
4. What sort is 1, 3, 6, 10, 15? *Quadratic: the second difference is 1.*
5. An arithmetic sequence has T_3 = 14 and T_7 = 34. Find d and T_1. *4 steps are 20, so d = 5 and T_1 = 4*
