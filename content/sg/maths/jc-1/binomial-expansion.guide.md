## Choose a letter from every bracket

(a + b)^3 = (a + b)(a + b)(a + b). To multiply out, you take one letter from each bracket and collect all possible choices. For a^2b you must choose the bracket that gives the b: 3 ways. That is **why** the coefficients are the numbers ⁿC_r from the chapter on permutations and combinations. The term a^(n − r)b^r arises as often as you can choose r brackets out of n.

(a + b)^n = a^n + ⁿC₁a^(n − 1)b + ⁿC₂a^(n − 2)b^2 + … + b^n

This formula stands in the formula list MF27. Understanding it does not.

## Pascal’s triangle

| n | |
| 0 | 1 |
| 1 | 1 1 |
| 2 | 1 2 1 |
| 3 | 1 3 3 1 |
| 4 | 1 4 6 4 1 |
| 5 | 1 5 10 10 5 1 |

Each number is the sum of the two above it. In terms of choosing: among n + 1 people is one called Wei. Teams with r people either contain Wei (choose r − 1 from the other n) or not (choose r from n). So the two numbers add up.

::: Full expansion
? Expand (2x − 3)^4.
Coefficients 1 4 6 4 1, with a = 2x and b = −3
16x^4 + 4 × 8x^3 × (−3) + 6 × 4x^2 × 9 + 4 × 2x × (−27) + 81
= 16x^4 − 96x^3 + 216x^2 − 216x + 81
:::

Check with x = 1: (−1)^4 = 1, and 16 − 96 + 216 − 216 + 81 = 1. This check takes five seconds.

## One term only

The general term is T_(r + 1) = ⁿC_r a^(n − r)b^r. Note r + 1: the third term has r = 2.

::: Term independent of x
? Find the term independent of x in (x^2 + {2//x})^9.
General: ⁹C_r (x^2)^(9 − r) (2x^(−1))^r = ⁹C_r 2^r x^(18 − 3r)
18 − 3r = 0, r = 6
⁹C₆ × 2^6 = 84 × 64
= 5376
:::

If r does not come out as a whole number, then there is no such term. For x^2 in the same expansion you would need r = {16/3}: the coefficient is 0.

::: Product with another bracket
? Find the coefficient of x^3 in (1 − 2x)(1 + 3x)^6.
In (1 + 3x)^6: x^3: 20 × 27 = 540, x^2: 15 × 9 = 135
1 × 540 − 2 × 135
= 270
:::

Ask: which pairs of terms give x^3? Only these, nothing else needs to be calculated.

::: Unknown n
? In (1 + 2x)^n the coefficient of x^2 is 112. Find n.
{n(n − 1)//2} × 4 = 112
n^2 − n − 56 = 0
(n − 8)(n + 7) = 0
= n = 8
:::

## Any index: a series without end

For an index that is not a positive integer, choosing brackets makes no sense. What does (1 + x)^(1/2) mean, "half a bracket"? Newton noticed that the formula still works, if you write it like this:

(1 + x)^n = 1 + nx + {n(n − 1)//2!}x^2 + {n(n − 1)(n − 2)//3!}x^3 + …

Now it never stops, and it is valid only for **|x| < 1**. In the H2 syllabus this belongs to the standard series in the topic Maclaurin series. Look there for the reason.

::: Make a 1 first
? Expand (4 + x)^(1/2) up to x^2 and state for which x it holds.
(4 + x)^(1/2) = 2(1 + {x//4})^(1/2)
2(1 + {x//8} − {1/8} × {x^2//16})
= 2 + {x//4} − {x^2//64}, for |x| < 4
:::

The 4 must come out **with** its power: 4^(1/2) = 2.

::: An approximation
? Use it for √4.1.
2 + 0.025 − 0.000 156 25
= 2.024 84 (5 d.p.; the calculator says 2.024 85)
:::

## Where it is used

- P(X = r) = ⁿC_r p^r (1 − p)^(n − r) is one term of the expansion of (p + q)^n. All terms together make 1, since p + q = 1. That is the binomial distribution of JC 2.
- Put a = b = 1: 2^n = sum of the nth row of Pascal’s triangle. A set of n elements has 2^n subsets.

## Common mistakes

1. (3x)^2 = 3x^2 <!--wrong-->
2. Sign of b forgotten: (−3)^3 = −27
3. "Term" and "coefficient" mixed up. The term contains the x.
4. Validity |x| < 1 instead of |{x//4}| < 1

## Check yourself

1. Find the coefficient of x^4 in (3 − x)^6.
2. Find the 5th term of (1 + 2x)^7.
3. Find the term in x^3 in (x + {1//x})^7.
4. Expand (1 + x)^(−1) up to x^3. Which series do you recognise?

*(1: 15 × 9 = 135. 2: 560x^4. 3: 21x^3. 4: 1 − x + x^2 − x^3, a GP with ratio −x)*
