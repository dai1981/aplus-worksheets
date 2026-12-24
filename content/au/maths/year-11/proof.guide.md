## Thirty-one dominoes

A chessboard has 64 squares. 32 dominoes, each covering two squares, fill it easily. Now cut off two *opposite corners*. 62 squares are left. Can you cover them with 31 dominoes?

You could try for hours. But here's an argument that settles it for ever: each domino always covers one white and one black square. So 31 dominoes cover 31 white and 31 black ones. Opposite corners have the *same* colour, though. There are 32 of one colour and 30 of the other. **It can't be done.**

That's what a proof can do: it doesn't say, "I haven't found a way", but, "There is none, and nobody needs to look any further."

## The language

- **If P, then Q** (P ⇒ Q): whenever P is true, Q is as well.
- The **converse** is Q ⇒ P. It may be false! "If it's a wombat, it's a mammal" is true. The other way round isn't.
- The **contrapositive** is not Q ⇒ not P. It's always *just as true* as the original. "If it isn't a mammal, it isn't a wombat."
- **P ⇔ Q** (if and only if): both directions. You have to prove both.

| Statement | Its opposite |
| All swans are white. | There's **at least one** that isn't. |
| Some number does it. | **No** number does it. |
| A and B | not A **or** not B |

For centuries everybody in Europe was sure that all swans are white. Then in 1697 Dutch sailors saw black ones on a river in Western Australia. It's been called the Swan River ever since. One single **counterexample** is enough to bring down an "all". But no number of examples is enough to prove one.

## 1. Direct proof

Begin with what you know. Write it in letters. Transform it.

An even number is 2k, an odd one 2k + 1, consecutive ones n and n + 1. *Two different* odd numbers need two letters!

::: The square of an odd number
? Show: the square of an odd number always leaves a remainder of 1 when divided by 8.
(2k + 1)^2 = 4k^2 + 4k + 1
4k(k + 1) + 1
One of k and k + 1 is even, so k(k + 1) is even.
So 4k(k + 1) is a multiple of 8.
= Remainder 1. Check: 9, 25, 49, 81 ✓.
:::

## 2. Case by case

If there are only a few possibilities, go through *all* of them.

::: Squares and 3
? Show: a square number never leaves a remainder of 2 when divided by 3.
n = 3k: 9k^2, remainder 0
n = 3k + 1: 9k^2 + 6k + 1, remainder 1
n = 3k + 2: 9k^2 + 12k + 4, remainder 1
= Every number is one of the three, so never 2.
:::

Now you know without a calculator that 12 345 677 isn't a square number. (Digit sum 35, remainder 2.)

## 3. The contrapositive

"If n^2 is even, then n is even." Directly that's awkward. Take the contrapositive: "If n is odd, then n^2 is odd." (2k + 1)^2 = 2(2k^2 + 2k) + 1. Done, in one line. Always think of this if the "then" part is easier to work with than the "if" part.

## 4. By contradiction

Suppose the opposite is true. Go on until something impossible comes out. Then the assumption was wrong.

**There are infinitely many prime numbers.** This proof's about 2300 years old and comes from Euclid. Suppose there were only finitely many: p_1, p_2, …, p_n. Multiply them all together and add 1. The new number leaves a remainder of 1 when you divide it by *any* of them. But every number above 1 has got a prime factor. So there's one that isn't on the list. Contradiction!

Careful: this doesn't mean the new number is prime itself. 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30 031 = 59 × 509. But 59 and 509 weren't on the list, and that's all you need.

::: Irrational
? Show that log_2 3 is irrational.
Suppose log_2 3 = {a//b} with whole numbers a, b > 0.
Then 2^(a/b) = 3, so 2^a = 3^b.
The left side is even, and the right side is odd.
= That's impossible, so it's irrational.
:::

The first sentence is always "Suppose …", and it's the exact opposite of what you want to show. The last one is: "This contradicts … So …"

## 5. Pigeonholes

If 11 pigeons sit in 10 holes, then there are at least two in one hole. It sounds almost silly. But with it you can prove amazing things.

- In your drawer there are black, white and blue socks. How many do you have to take out in the dark to be sure of a pair? 4.
- In Sydney there are certainly two people with exactly the same number of hairs on their heads! Nobody has more than about 200 000 hairs, but there are over 5 million people.
- Among any five whole numbers there are always two whose difference is a multiple of 4. (Which are the holes? The four remainders.)

The art is in finding out what the pigeons and what the holes are.

## Find the mistake

Let a = b. Then a^2 = ab. Subtract b^2: a^2 − b^2 = ab − b^2. Factorise: (a + b)(a − b) = b(a − b). Divide by (a − b): a + b = b. With a = b = 1 you get: 2 is equal to 1!

Every step looks clean. One of them isn't allowed. Which? (Put a = b = 1 into every line and look for the first one that doesn't fit.)

## How to write it down

1. Say what you're starting from: "Let n be any odd number."
2. A reason for every step.
3. *Sentences*, not only lines with formulas.
4. Never start with what you want to show.
5. Say at the end that you've finished, with ∎ or "as required".

Then read it to someone. If they can ask "Why?" and you haven't got an answer, there's a gap there.

## For parents and carers

Try this at the table. "Four people shake hands, but not everybody with everybody. Prove that there are always two who've shaken the same number of hands." Nobody needs any formulas, only patience, pigeonholes and one clever remark. (Each person shook 0, 1, 2 or 3 hands. Can 0 and 3 *both* occur?)
