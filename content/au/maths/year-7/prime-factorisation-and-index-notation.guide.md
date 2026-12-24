## Short for long

2 × 2 × 2 × 2 × 2 × 2 is a nuisance to write, and it's easy to miscount. 2^6 says the same. The **base** 2 tells you *what* is multiplied, and the **exponent** (or index) 6 says *how many* of them there are.

It's just like 5 + 5 + 5 = 3 × 5. Multiplication is short for adding, and a power is short for multiplying.

| | Written out | Value |
| 2^5 | 2 × 2 × 2 × 2 × 2 | 32 |
| 5^2 | 5 × 5 | 25 |
| 3^4 | 3 × 3 × 3 × 3 | 81 |
| 10^6 | six tens | 1 000 000 |

Base and exponent can't be swapped: 2^5 and 5^2 are different. And 2^5 isn't 10. If you double something five times, starting from 1, you go 2, 4, 8, 16, 32.

An exponent of 1 is usually left out: 7 is 7^1.

## Taking a number to bits

Every whole number above 1 is either prime, or can be broken down until only primes are left. There are two ways of doing it. Choose the one you like.

**The tree.** Split wherever you see something.

!tree 90(9(3,3),10(2,5)) | 90 = 2 × 3 × 3 × 5 = 2 × 3^2 × 5

**The ladder.** Divide by the smallest prime for as long as you can, then by the next one.

| Divide by | leaves |
| | 420 |
| 2 | 210 |
| 2 | 105 |
| 3 | 35 |
| 5 | 7 |
| 7 | 1 |

Down the left side you can read it off: 420 = 2^2 × 3 × 5 × 7. The ladder is safer with large numbers, because no branch gets forgotten.

Finish by multiplying back: 4 × 3 = 12, 12 × 5 = 60, 60 × 7 = 420. That takes five seconds.

**Typical slips:** stopping at 9, 15 or 21 because they *look* finished. Or writing 2^2 + 3 + 5 + 7, with plus signs. It's a product!

## What the factorisation tells you

With the primes in front of you, you can answer questions about the number without calculating.

::: Reading the code
? n = 2^3 × 3 × 5^2. Is n divisible by 15? By 16? How many zeros are there at the end?
15 = 3 × 5. Both are in it. Yes.
16 = 2^4. There are only three 2s. No.
A zero needs one 2 and one 5. You can make two such pairs.
= yes, no, two zeros (n = 600)
:::

::: Is it a square?
? Which of these is a perfect square: 2^4 × 3^2 or 2^3 × 3^2?
For a square you must be able to share the primes out into two equal groups.
2^4 × 3^2 = (2^2 × 3) × (2^2 × 3) = 12 × 12
2^3 can't be shared equally.
= 2^4 × 3^2 = 144
:::

So a number is a perfect square exactly when all the exponents are **even**. That's a quick test even for giants.

## HCF and LCM without lists

You need the highest common factor when you want to split things up evenly or simplify, and the lowest common multiple when things have to meet again, or for a common denominator.

::: Both at once
? Find the HCF and the LCM of 60 and 72.
60 = 2^2 × 3 × 5
72 = 2^3 × 3^2
HCF, what *both* have: 2^2 × 3 = 12
LCM, what you need so that *both* fit in: 2^3 × 3^2 × 5 = 360
= HCF 12, LCM 360
:::

For the HCF take the **smaller** exponent of each common prime. For the LCM take the **larger** exponent of every prime. A check: 12 × 360 = 4320, and 60 × 72 = 4320 too. That always works for two numbers. Can you see why?

::: Two ferries
? One ferry leaves every 24 minutes and another one every 45. At 8:00 both leave together. When is the next time?
24 = 2^3 × 3 and 45 = 3^2 × 5
LCM = 2^3 × 3^2 × 5 = 360 minutes
= 6 hours later, at 2 pm
:::

Which one do you need? If the answer has to be *smaller* than the numbers (sharing, cutting up), it's the HCF. If it has to be *bigger* (meeting again), it's the LCM.

## Counting factors

How many factors does 72 = 2^3 × 3^2 have? Each factor is made out of some of these primes: none, one, two or three 2s (4 possibilities), and none, one or two 3s (3 possibilities). That makes 4 × 3 = 12 factors.

Check with a list: 1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72. Twelve!

So: add 1 to every exponent and multiply. How many factors has 1000? And which number under 100 has the most? (There are several, with 12 each.)

## Never the same twice

That every number has only *one* prime factorisation is so important that it has a name: the **fundamental theorem of arithmetic**. Whichever way two people split up 420, they end up with the same primes. It's the reason why primes are often called the atoms of the numbers.

There's an endless supply of them. The Greek mathematician Euclid showed over 2000 years ago that the list of primes never stops. His idea: multiply all the primes you know and add 1. The result can't be divided by any of them, because there's always 1 left over. So there must be another prime.

## For parents and carers

Your child may be fluent with factor trees and still not know what they're for. Ask for the use: "There are 48 sandwiches and 60 pieces of fruit. How many identical plates can you make at most?" (12.) Whoever then writes out the primes has understood the unit.
