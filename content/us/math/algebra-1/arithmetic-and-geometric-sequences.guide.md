## Two questions for every sequence

Write the small steps between the terms before you do anything else. First try minus, then try divided by.

| Sequence | Differences | Quotients | Kind |
| 7, 12, 17, 22 | 5, 5, 5 | not equal | arithmetic |
| 5, 15, 45, 135 | 10, 30, 90 | 3, 3, 3 | geometric |
| 40, 34, 28, 22 | −6, −6, −6 | not equal | arithmetic |
| 81, 27, 9, 3 | −54, −18, −6 | {1/3}, {1/3}, {1/3} | geometric |
| 1, 4, 9, 16 | 3, 5, 7 | not equal | neither |

A falling sequence can be either kind. And always check at least **three** steps. The start 2, 4 could go on as 6 or as 8, and nobody can know.

## The fence problem

The most frequent mistake with sequences has nothing to do with algebra. It is a counting mistake.

A fence with 10 posts has only 9 gaps. In the same way, from term 1 to term 10 you make only **9** steps.

::: Nine steps, not ten
? What is the 10th term of 7, 12, 17, 22, …?
From term 1 to term 10 there are 9 steps of 5.
7 + 9 × 5 = 52.
= 52
:::

That is all that the formula a_n = a_1 + (n − 1)d says: start, plus one step fewer than the number of the term. For a geometric sequence it is a_n = a_1 · r^(n − 1): the start, times the ratio, one time fewer than n.

::: The same idea with times
? What is the 6th term of 5, 15, 45, …?
5 steps, each times 3: 3^5 = 243.
5 × 243 = 1,215.
= 1,215
:::

## Term zero

There is a second way that many people like better. Go one step **back** from the first term. For 7, 12, 17, …, term zero would be 2. Now you make exactly n steps, and the rule is 5n + 2.

This shows why an arithmetic sequence is a linear function in disguise. The difference is the slope, and term zero is the y-intercept.

!fn 0 6 0 34 1 4 2+5*x@0:6 o,0,2 1,7 2,12 3,17 4,22 5,27 | The terms 7, 12, 17, 22, 27 lie on the line y = 5x + 2. The open dot is term zero.

The dots are not connected in the sequence itself. There is no term number 2.5. For a geometric sequence, the dots lie on an exponential curve instead.

## Is it in the list?

::: Solve for n
? Is 143 a term of 7, 12, 17, 22, …?
Set the rule equal to 143: 5n + 2 = 143.
5n = 141, so n = 28.2.
There is no term number 28.2.
= No
:::

You can also see it without a calculation: all terms end in 7 or 2.

## Two terms far apart

::: Fill the gap
? In an arithmetic sequence, a_4 = 19 and a_9 = 54. Find a_1.
From term 4 to term 9 there are 5 steps, and they cover 54 − 19 = 35.
One step is 35 ÷ 5 = 7.
Back from term 4 to term 1: 3 steps, 19 − 21 = −2.
= a_1 = −2
:::

In a geometric sequence you divide instead. If a_2 = 6 and a_5 = 162, three steps multiply by 162 ÷ 6 = 27. Since 3^3 = 27, the ratio is 3, and the first term is 6 ÷ 3 = 2.

## Recursive and explicit

| | Recursive | Explicit |
| What it tells you | the start, and how to get the next term | a direct calculation for any term |
| Example | a_1 = 7, a_n = a_(n − 1) + 5 | a_n = 5n + 2 |
| Good for | understanding, and spreadsheets | the 200th term |

Read a_(n − 1) as "the term before". So the recursive line above says in words: start with 7, and then always take the term before and add 5. If you see "times" in the recursive rule, the sequence is geometric. A recursive rule without a start is incomplete, because "add 5" also describes 1, 6, 11, …

## Patterns made of sticks

A row of squares is built with sticks. One square needs 4 sticks. Each further square shares one side with its neighbor, so it needs only 3 more.

| Squares | Sticks |
| 1 | 4 |
| 2 | 7 |
| 3 | 10 |
| 4 | 13 |
| n | 3n + 1 |

Why +1? Imagine the very first upright stick alone. Then each square adds three sticks. If you can explain **every** number of a rule with the picture, you do not have to hope that it is right.

## Which one for real life?

You put $20 into a jar every week: arithmetic. A ball bounces back to 60% of its height each time: geometric. A theater has 2 more seats in each row than in the row in front of it: arithmetic. A photo is shared by everyone with 4 more people: geometric. Ask whether the change depends on how much is already there. If it does, you multiply.
