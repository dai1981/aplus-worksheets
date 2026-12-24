## Can you make a rectangle?

Take 12 counters. Lay them out as a full rectangle. You'll find 3 rows of 4, or 2 rows of 6. Now add one counter. With 13, you can try as long as you like: there's only one long line.

!array 3 4 | 12 counters: also 2 rows of 6, or 1 row of 12.

The numbers that can make *only* a line are called **prime**. All the others (from 4 on) are **composite**: they're put together out of smaller ones.

And 1? A single counter. It has only one factor, itself. A prime needs exactly two. So 1 is neither prime nor composite. That's not a nasty trick, there's a good reason for it, and you'll find it further down.

## Catch the primes

Over 2200 years ago, Eratosthenes in Egypt had an idea for finding all primes without any calculating: a sieve. Write the numbers from 2 to 50.

1. Circle 2. Cross out every other multiple of 2.
2. The next number that isn't crossed out is 3. Circle it. Cross out the multiples of 3.
3. Next comes 5, then 7. Do the same.
4. Circle everything that's left.

You'll have 15 primes: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47.

Why can you stop after 7? The next prime is 11, and 11 × 11 = 121. That's far outside your list, so nothing new would be crossed out.

::: Is 91 prime?
? It looks prime. Is it?
Not even, so not a multiple of 2. 9 + 1 = 10, so not a multiple of 3. Doesn't end in 0 or 5.
Try 7: 7 × 13 = 91.
= No, it is composite
:::

::: Is 97 prime?
? Which numbers do you have to test?
Only primes up to 9, because 10 × 10 is already more than 97.
2: no. 3: 9 + 7 = 16, no. 5: no. 7: 7 × 13 = 91 and 7 × 14 = 98, no.
= Yes, 97 is prime
:::

The impostors that most people fall for: 39, 51, 57, 87 and 91. They're odd, and they look innocent. Check the digit sum: 5 + 7 = 12, so 57 is a multiple of 3.

## Squares are really square

!draw 360 90 ; o 30 70 9 H+G ; o 110 70 9 H+G ; o 110 46 9 H+G ; o 134 70 9 H+G ; o 134 46 9 H+G ; o 230 70 9 H+G ; o 230 46 9 H+G ; o 230 22 9 H+G ; o 254 70 9 H+G ; o 254 46 9 H+G ; o 254 22 9 H+G ; o 278 70 9 H+G ; o 278 46 9 H+G ; o 278 22 9 H+G | 1, 4 and 9 counters.

Arrange 9 counters as 3 by 3 and you get a square. That's where the name comes from. 3 × 3 is written 3^2, "three squared".

| n | 6 | 7 | 8 | 9 | 11 | 12 |
| n^2 | 36 | 49 | 64 | 81 | 121 | 144 |

**The little 2 isn't "times 2".** 7^2 is 7 × 7 = 49, not 14. If you're not sure, draw it.

Look at the steps from one square to the next: 1, 4, 9, 16, 25. You add 3, then 5, then 7, then 9. Always the next odd number! With counters you can see why: to make a 3 by 3 square into a 4 by 4 one, you put a new row and a new column along two sides, and one counter in the corner. 3 + 3 + 1 = 7.

Backwards it's called the **square root**. √64 asks: which number times itself makes 64? It's 8. Careful, it's not half: half of 64 is 32.

And here's a riddle. Most numbers have an *even* number of factors, because they come in pairs. 12: 1 and 12, 2 and 6, 3 and 4. But 16 has five: 1, 2, 4, 8, 16. Why? (The 4 is its own partner.) Only square numbers do this.

## The DNA of a number

Break a number into two factors. Break these up again, and go on until only primes are left.

!tree 60(6(2,3),10(2,5)) | Start with 6 × 10 …

!tree 60(4(2,2),15(3,5)) | … or with 4 × 15. The primes at the ends are the same.

60 = 2 × 2 × 3 × 5. Whichever way you begin, you always end up with the same primes. Every number has its own set, like DNA.

And now you can see why 1 isn't allowed to be a prime. If it were, you could write 60 = 1 × 2 × 2 × 3 × 5, or 1 × 1 × 2 × 2 × 3 × 5, and so on. There'd be no end to it.

## What's it good for?

If you know what's inside a number, you can rearrange it.

::: Hunt for tens
? 35 × 16
35 = 5 × 7 and 16 = 2 × 8.
5 × 2 = 10 and 7 × 8 = 56.
10 × 56 = 560
= 560
:::

::: Divide in small steps
? 252 ÷ 18
18 = 2 × 9, so first halve: 252 ÷ 2 = 126.
126 ÷ 9 = 14
= 14
:::

::: The class photo
? 53 students are to stand in equal rows. The photographer is in despair. What can she do?
53 is prime, so only one row of 53 works.
With the teacher there are 54 people: 6 rows of 9.
= Ask the teacher to join in
:::

Primes also protect your messages. When you send something over the internet, computers use products of two gigantic primes. Multiplying them is quick. Finding out which two they were would take longer than you'll live.

## Prime climb

Two players, one hundred square, two dice. Start at 1. Roll and move forward by the *sum* or by the *product* of the dice; you choose. If you land on a prime, roll again. If you land on a square number, jump to the next square number. First to reach 100 wins. Which numbers do you want to land on, and how do you get there?

## For parents and carers

Learning primes by heart isn't necessary. It's enough if your child can *check* a number under 100 in half a minute with 2, 3, 5 and 7. What does help a lot is knowing the squares up to 12 × 12 without thinking. Ask one or two while you're waiting at the lights, and sometimes ask backwards: "What squared is 81?"
