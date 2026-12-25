## A circle with chords

Put points on a circle, join all of them. How many regions?

| Points | 1 | 2 | 3 | 4 | 5 |
| Regions | 1 | 2 | 4 | 8 | 16 |

So with 6 points: 32! Everyone's sure. Count them. It's **31**.

Five examples, a wonderful pattern, and wrong. That's why mathematicians want a proof. In science 1000 successful experiments are strong evidence. In maths they're only a good reason to start looking.

## Give the numbers names

A proof about *all* numbers needs letters that contain them all.

| In words | In letters |
| an even number | 2n |
| an odd number | 2n + 1 |
| two consecutive numbers | n, n + 1 |
| two odd numbers (any) | 2m + 1 and 2n + 1 |
| a multiple of 3 plus 1 | 3n + 1 |

For two *different* numbers you need two different letters. 2n + 1 and 2n + 1 would be the same number twice.

::: The product of two odd numbers is odd
? (2m + 1)(2n + 1) = 4mn + 2m + 2n + 1
= 2(2mn + m + n) + 1
The bracket is a whole number.
= 2 × something + 1, so odd ∎
:::

The last line is what it's all about. Without "the bracket's a whole number, so …" it's only a calculation.

## The number trick

*Think of a two-digit number. Subtract the sum of its digits.* 73 − 10 = 63. 58 − 13 = 45. Always divisible by 9. Why?

The number is 10a + b, the sum is a + b. 10a + b − a − b = **9a**. ∎ And you even learn more than you wanted: it depends only on the first digit.

## All the cases

*n² + n is always even.* n even: even + even. n odd: odd + odd = even. Two cases, no more, finished. Or more elegantly: n(n + 1), and of two neighbours one's always even.

It's important that you've really got **all** the cases. "n = 1, 2, 3, 4" aren't cases, but examples.

## Suppose it weren't true

::: There are infinitely many primes (Euclid)
? Suppose there were only finitely many: p₁, p₂, … up to p_k.
Multiply them all and add 1: N = p₁ × p₂ × … × p_k + 1
None of the primes on the list divides N: there's always a remainder of 1.
But N has some prime factor. It's missing from the list.
= contradiction. So no list is complete ∎
:::

2300 years old, five lines. With 2, 3, 5, 7, 11, 13 you get N = 30 031 = 59 × 509. N itself needn't be prime. But 59 and 509 weren't on the list.

## One is enough to destroy it

- "All odd numbers bigger than 1 are prime." 9.
- "If a² > b², then a > b." a = −3, b = 2.
- "n² − n + 41 is always prime." It's right for 40 numbers in a row! At n = 41 it's 41².

To *refute* something you look for the unusual ones: 0, 1, negative numbers, fractions.

## If … then

"If it's raining, the ground's wet." Turned round: "If the ground's wet, it's raining." No! There are garden hoses.

A statement and its **converse** are two different things. "If a number's divisible by 6, it's even" ✓. Converse: 4 ✗. But the **contrapositive** is always true at the same time: "If it isn't even, it isn't divisible by 6."

It makes proofs easier. *If n² is even, n is even.* Hard forwards. Contrapositive: if n is odd, n² is odd. We've just proved that.

## Mistakes that look like proofs

- *Beginning with what you want to show*, and ending at 0 = 0. From something false you can get to something true as well: −1 = 1, squared 1 = 1.
- Dividing by something that may be 0.
- "Obviously". If it's obvious, one line is enough. Write it.

Where do I need it? In *Demonstrate mathematical reasoning*, in every "Show that …" question, and in **New Zealand Scholarship**. There it's half of the paper.

## Try these

1. Show that the sum of three consecutive numbers is divisible by 3.
2. Show that the difference between the squares of two consecutive numbers is odd.
3. Refute: "√(a + b) = √a + √b".
4. Show that a three-digit number abc is divisible by 9 if a + b + c is.

*Answers: 3n + 3 = 3(n + 1). (n + 1)² − n² = 2n + 1. a = b = 1: √2 isn't 2. 100a + 10b + c = 99a + 9b + (a + b + c).*

## For families

Do the number trick at dinner: "Two-digit number, minus the sum of its digits. Add the digits of the result. You've got 9!" (It works for every two-digit number.) When everyone's amazed, your student has to explain it. With a serviette and the letters a and b. That's a proof with an audience.
