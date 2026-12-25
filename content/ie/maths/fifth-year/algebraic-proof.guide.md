## The 1089 trick

Ask a friend to write a three-digit number whose first digit is at least 2 more than the last. Say 742.

- Reverse it and subtract: 742 − 247 = 495
- Reverse the answer and add: 495 + 594 = 1089

Try another. It is 1089 again. You may try twenty numbers and still not know whether it works for all of them. Only algebra can say *always*.

Let the digits be a, b and c. The number is worth 100a + 10b + c, and its reverse is 100c + 10b + a.

::: Why the middle digit does not matter
? Subtract the reverse from the number.
100a + 10b + c − 100c − 10b − a
99a − 99c
= 99(a − c)
:::

So after the first step you are left with a multiple of 99: 198, 297, 396, 495 and so on up to 891. In every one of these the middle digit is 9 and the outer two add up to 9. Add such a number to its reverse and you get 9 hundreds, 18 tens and 9 units. That is 1089, every time.

## Testing is not proving

| You do this | What you have shown |
| one example that works | nothing yet |
| a thousand examples that work | that it is worth trying to prove |
| one example that fails | the claim is **false**, finished |
| algebra with letters | it holds for every number the letters can stand for |

Take n^2 + n + 41. Put in n = 1, 2, 3 and so on, and you get a prime number again and again, right up to n = 39. At n = 40 it breaks: 40^2 + 40 + 41 is 41 × 41. Thirty-nine good examples in a row were worth nothing.

## Turning words into letters

Everything depends on the first line. Choose it well and the rest is ordinary algebra.

| Words | Letters (n is an integer) |
| an even number | 2n |
| an odd number | 2n + 1 |
| two **different** odd numbers | 2n + 1 and 2m + 1 |
| consecutive integers | n, n + 1, n + 2 |
| a multiple of 7 | 7n |
| not a multiple of 3 | 3n + 1 or 3n + 2 |

The third row is the one people miss. If you call both odd numbers 2n + 1, you have only proved something about a number and itself.

::: Two different odd numbers
? Prove that the product of any two odd numbers is odd.
(2n + 1)(2m + 1) = 4nm + 2n + 2m + 1
Take 2 out of the first three terms: 2(2nm + n + m) + 1
The bracket is an integer, so this is twice an integer, plus 1.
= The product is odd.
:::

## Say what the last line means

A proof ends with a **sentence**, not with an expression. To show that something is a multiple of 8, bring it to the form 8 × (an integer) and then say so.

::: Squares of odd numbers
? Prove that the square of an odd number is always 1 more than a multiple of 8.
(2n + 1)^2 = 4n^2 + 4n + 1, which is 4n(n + 1) + 1
n and n + 1 are neighbours, so one of them is even and n(n + 1) = 2k.
4 × 2k + 1
= 8k + 1, which is 1 more than a multiple of 8.
:::

“One of two neighbours is even” is a small fact that opens a great many proofs. Another is “one of three neighbours is a multiple of 3”.

## Proving an identity or an inequality

Start on **one** side and work until it turns into the other. Do not begin by writing down the thing you want to prove and playing with both sides: you would be using it before you have earned it.

For an inequality, look at the difference and try to make a square. To show that a^2 + b^2 ≥ 2ab, note that a^2 + b^2 − 2ab is (a − b)^2, and a square is never negative.

## On the Leaving Certificate

At Higher Level you will also need proof by contradiction, such as the one that √2 is irrational, and proof by induction. Both rest on the same habit: every line follows from the one before, and you can say why.

## Check yourself

1. Prove that the sum of three consecutive integers is a multiple of 3.
2. Find a counterexample: “If n is prime, then 2n + 1 is prime.”
3. In the 1089 trick, why must the first and last digits differ by at least 2?

*Answers: 1. n + n + 1 + n + 2 is 3(n + 1). 2. n = 7 gives 15. 3. If they differ by 1, the first answer is 99, which has only two digits. It still works if you treat it as 099.*
