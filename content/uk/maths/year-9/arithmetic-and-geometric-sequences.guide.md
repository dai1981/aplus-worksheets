## Two offers

Your aunt offers you a choice for the next 12 months.

- **Offer A:** £20 in the first month, and £5 more each month.
- **Offer B:** £1 in the first month, and *twice* as much each month.

| Month | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
| A | 20 | 25 | 30 | 35 | 45 | 55 | 65 | 75 |
| B | 1 | 2 | 4 | 8 | 32 | 128 | 512 | 2,048 |

At first B looks silly. In month 12 it pays £2,048. That is the difference between adding and multiplying.

- **Arithmetic:** always *add* the same number (the common difference).
- **Geometric:** always *multiply* by the same number (the common ratio).

## How do you find out which it is?

Subtract neighbours. All the same? Arithmetic. If not, **divide** neighbours. All the same? Geometric. Neither? Then look for something else.

::: Sort them
? 7, 11, 15, 19 … 3, 6, 12, 24 … 1, 4, 9, 16 … 80, 40, 20, 10 … 9, 4, −1, −6 …
The first: + 4. The second: × 2. The third: neither (squares).
The fourth: × {1/2}. The fifth: − 5.
= Arithmetic: 1st and 5th. Geometric: 2nd and 4th.
:::

Getting smaller isn’t a sign of anything. You can add −5, or multiply by {1/2}.

## The nth term of an arithmetic sequence

Take 7, 11, 15, 19. It goes up in 4s, so it is a cousin of the 4 times table: 4, 8, 12, 16. Every number is 3 larger. So **4n + 3**.

::: Going down
? 20, 17, 14, 11 …
It goes down in 3s: −3n gives −3, −6, −9.
From −3 to 20 you add 23.
= 23 − 3n
:::

Check with n = 4: 23 − 12 = 11 ✓. Always test one that you didn’t use.

## What can you do with it?

::: The 100th term
? What is the 100th term of 4n + 3?
= 403
:::

::: Is 201 in it?
? Does 201 belong to 4n + 3?
4n = 198, so n = 49.5
= No. There’s no "49 and a halfth" term.
:::

::: The first one past 500
? Which is the first term larger than 500?
4n + 3 > 500, so n > 124.25
n = 125: 4 × 125 + 3
= 503
:::

::: From two terms
? The 3rd term of an arithmetic sequence is 14 and the 7th is 38. What is the first?
From the 3rd to the 7th there are 4 steps, and it grows by 24. One step: 6.
Go back two steps from 14.
= 2
:::

## Geometric sequences

To go back, divide. To find a missing term in the middle, look for the ratio.

::: Fill the gap
? 5, ?, 45 … What is missing, if all the terms are positive?
Two steps make × 9. So one step is × 3.
= 15
:::

If negative numbers are allowed, −15 works too! 5, −15, 45: the ratio is −3, and the signs take turns.

| Ratio | What happens |
| more than 1 | grows faster and faster |
| 1 | nothing |
| between 0 and 1 | shrinks towards 0, but never gets there |
| negative | jumps between + and − |

## Fold it

A sheet of paper is 0.1 mm thick. Each fold doubles it. After 7 folds it’s 12.8 mm, and already very hard to fold. After 42 folds? 0.1 mm × 2⁴² is about 440,000 km. Further than the **Moon**. Nobody has ever managed more than 12 or 13 folds.

## A paper pattern that shrinks

A sheet of A4 is half of A3. A5 is half of A4. The areas make a geometric sequence with ratio {1/2}. A0 has exactly 1 m². So what’s the area of A4? Halve it four times: {1/16} m². With paper of 80 g per m², one sheet of A4 weighs 80 ÷ 16 = 5 g. That’s handy at the post office!

## Neither one nor the other

- 1, 3, 6, 10: add one more each time. *Triangular numbers.*
- 1, 4, 9, 16: *squares*. The differences are 3, 5, 7.
- 1, 8, 27, 64: *cubes*.
- 1, 1, 2, 3, 5, 8: each is the sum of the two before it. *Fibonacci.*

::: Look at the second differences
? 3, 6, 11, 18, 27 …
Differences: 3, 5, 7, 9. They go up by 2 each time, like those of the squares.
Compare with 1, 4, 9, 16, 25: always 2 more.
= n² + 2
:::

## A question to argue about

What comes next: 1, 2, 4, …? You might say 8. A friend says 7 (add 1, add 2, add 3). Both are right! A few numbers never decide a sequence. You need the *rule*. So in an exam read carefully: does it say "arithmetic", "geometric" or neither?
