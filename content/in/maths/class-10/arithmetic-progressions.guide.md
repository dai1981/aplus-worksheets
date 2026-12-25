## Steps down to the water

A *baori*, a stepwell of Rajasthan, gets narrower toward the bottom. Imagine one with 41 steps on the highest flight, 38 on the next, then 35, 32 and so on. Each flight has 3 fewer. How many are on the 12th flight? How many are there in all?

A list in which the same number is added every time is an **arithmetic progression**. Here the first term is 41 and the common difference −3. A difference may be negative, and it may be zero.

::: The 12th flight
? 41, 38, 35, …
To the 12th you take 11 steps of −3
41 + 11 × (−3) = 41 − 33
= 8
:::

Between 12 flights there are 11 gaps. So the formula has **n − 1**: aₙ = a + (n − 1)d. Whoever writes n × d has counted fence posts instead of gaps.

## Is it an AP?

Subtract **neighbours**, always the later one less the earlier one, and do it at least three times.

| List | Differences | AP? |
| 7, 3, −1, −5 | −4, −4, −4 | yes |
| 1, 4, 9, 16 | 3, 5, 7 | no |
| √2, √8, √18 | √2, √2 | yes, since √8 = 2√2 and √18 = 3√2 |
| 5, 5, 5, 5 | 0, 0, 0 | yes |

For three numbers a, b, c there is a shortcut: they form an AP if 2b = a + c. The one in the middle is the mean of its neighbours. So for k + 2, 4k − 6 and 3k − 2 write 2(4k − 6) = 4k, and k = 3.

## Which term? How many terms?

::: How many three-digit numbers are divisible by 7?
? The list begins with 105 and ends with 994
994 = 105 + (n − 1) × 7
889 ÷ 7 = 127, so n − 1 = 127
= 128
:::

If n does not come out as a **whole number**, the number is not in the list. Is 100 a term of 3, 7, 11, …? 97 ÷ 4 is not whole. So it is not.

## Adding from both ends

There is a story of little Gauss, who added the numbers up to 100 in a moment. But the rule is much older. Aryabhata gives it in 499: take the middle term and multiply by the number of terms, or take **half of the first and last together**.

::: Why it works
? 8 + 11 + 14 + 17 + 20 + 23
Write the same list backwards below it
8 + 23 = 31, 11 + 20 … each column gives 31
6 columns: 6 × 31 = 186, and that is twice the sum
= 93
:::

In letters: S = n/2 × (a + l), where l is the last term. If you do not know the last term, put in l = a + (n − 1)d. Then you have S = n/2 × [2a + (n − 1)d]. You do not need to learn two formulas. They are one.

For the stepwell with 12 flights: 12 ÷ 2 × (41 + 8) = 6 × 49 = 294 steps.

## Two answers for one sum

::: How many terms of 20, 18, 16, … make 110?
? Put everything into the formula
n/2 × [40 − 2(n − 1)] = 110
n(21 − n) = 110, so n² − 21n + 110 = 0
(n − 10)(n − 11) = 0
= 10 or 11 terms
:::

Both are right! The 11th term is 0, so it changes nothing. In other lists the later terms are negative and take away what had been too much. Always look at the terms before you reject an answer.

## When only the sum is given

If Sₙ = 3n² + 5n, then the first term is S₁ = 8. Every other term is the **difference of two sums**: aₙ = Sₙ − Sₙ₋₁. S₂ is 12 + 10 = 22, so the second term is 22 − 8 = 14, and d = 6. The list is 8, 14, 20, 26, …

## In the shop and at the bank

Which of these are progressions of this kind?

- You save ₹200 in the first month and each month ₹50 more. **Yes**, d = 50.
- An auto charges a fixed sum and then the same for every kilometre. **Yes**.
- Compound interest of 8% each year. **No**, there you multiply.
- A phone EMI of ₹1,499. **Yes**, with d = 0, though a rather dull one.

::: A gullak for a cycle
? Riya saves ₹200, ₹250, ₹300 … When does she have ₹6,000?
n/2 × [400 + 50(n − 1)] = 6,000
n(7 + n) = 240, so n² + 7n − 240 = 0
Try 12: 12 × 19 = 228. Try 13: 13 × 20 = 260
= In the 13th month she has more than ₹6,000
:::

The equation has no whole solution. The question *when* does have one. Read what is asked.

## Build it

Stack matchboxes or coins: 1 in the top row, 3 below, 5 below that. How many are in the 10th row, and how many in all? Then predict, before you build, how many rows you can make with 150 coins. How many are left over?
