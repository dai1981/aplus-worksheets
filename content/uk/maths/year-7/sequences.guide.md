## Two sorts of rule

3, 7, 11, 15, 19...

- **Term to term:** start at 3, add 4. Easy to say. But for the 100th term you have to go through all of them!
- **Position to term:** the nth term is 4n − 1. Now put n = 100: 399. Done.

The second sort is worth so much more that we give it a special name: *the nth term*.

## Where does 4n − 1 come from?

It goes up in 4s. So does the 4 times table. Write one under the other.

| Position n | 1 | 2 | 3 | 4 | 5 |
| 4n | 4 | 8 | 12 | 16 | 20 |
| Our sequence | 3 | 7 | 11 | 15 | 19 |

Each term is **1 less** than the 4 times table. So 4n − 1. That’s all there is to it. A sequence like this is a times table that has been shifted.

::: Do it
? Find the nth term of 9, 15, 21, 27...
It goes up in 6s: 6, 12, 18, 24.
Ours is always 3 more.
= 6n + 3
:::

::: Going down
? Find the nth term of 20, 17, 14, 11...
It goes in −3s: −3, −6, −9, −12.
From −3 to 20 is 23 more.
= 23 − 3n
:::

Check with n = 2: 23 − 6 = 17. ✓ Always check with the **second** term. The first one is where you got the number from.

## The wrong answer everybody gives

For 3, 7, 11, 15 many people write n + 4, because you add 4 each time. Test it. n + 4 gives 5, 6, 7, 8. That goes up in *ones*. The number that you go up by has to be **multiplied** by n.

## Is it in the sequence?

::: Is 150 in the sequence 4n − 1?
? 4n − 1 = 150
4n = 151
n = 37.75. There’s no term number 37.75!
= No
:::

There is a quicker way. All the terms of 4n − 1 are odd. 150 is even. No calculation needed.

::: How far?
? What is the first term of 4n − 1 that is over 1,000?
4n > 1,001. n > 250.25. So n = 251.
4 × 251 − 1
= 1,003
:::

## Patterns: let the picture tell you

!draw 440 130 ; r 16 68 24 24 H+G ; r 16 92 24 24 F+O ; r 40 92 24 24 H+G ; r 94 44 24 24 H+G ; r 94 68 24 24 H+G ; r 94 92 24 24 F+O ; r 118 92 24 24 H+G ; r 142 92 24 24 H+G ; r 196 20 24 24 H+G ; r 196 44 24 24 H+G ; r 196 68 24 24 H+G ; r 196 92 24 24 F+O ; r 220 92 24 24 H+G ; r 244 92 24 24 H+G ; r 268 92 24 24 H+G ; t 375 60 "two arms" 15 G ; t 375 84 "and a corner" 15 O | L shapes with 3, 5 and 7 tiles.

An L with arms of length n has two arms and a corner: 2n + 1. You didn’t even have to make a table! And the picture explains *why* the +1 is there.

::: Tables and chairs
? One square table seats 4. Two pushed together seat 6. Three seat 8. How many can sit at n tables? How many tables do 30 people need?
2 for each table, and 1 at each end: 2n + 2
2n + 2 = 30
= 14 tables
:::

If you double the number of tables, do you double the seats? 5 tables: 12. 10 tables: 22. No! Because of the ends.

## Not every sequence is linear

- **Square numbers:** 1, 4, 9, 16... The nth term is n². The gaps grow.
- **Triangular numbers:** 1, 3, 6, 10... Add 2, then 3, then 4.
- **Geometric:** 3, 6, 12, 24... *Multiply* by the same number each time.
- **Fibonacci:** 1, 1, 2, 3, 5, 8... Add the last two.

How can you tell? Look at the differences. If they’re all the same, it’s linear.

::: Which sort?
? 5, 10, 20, 40...
Differences: 5, 10, 20. Not the same.
Each one is twice the one before.
= Geometric. The next is 80.
:::

## Two triangles make a rectangle

What is the 100th triangular number, 1 + 2 + 3 + ... + 100? Put two of the triangles together, and you get a rectangle of 100 by 101. So it is half of that: **5,050**. The nth one is {n(n + 1)//2}.

They say that Carl Friedrich Gauss saw this when he was about nine, while the rest of his class was still adding.

## Is there only one answer?

What comes next: 1, 2, 4...? You would say 8, if you double. But it could be 7, if you add 1, then 2, then 3. **A few terms never fix a sequence.** You need a rule, or a picture. So a good answer starts with, "If it goes on like this..."

## Make a mystery

Write an nth term in secret, for example 5n − 7. Give your friend the 1st, 2nd and 10th terms only: −2, 3, 43. Can they find the rule? How few terms could you give them?
