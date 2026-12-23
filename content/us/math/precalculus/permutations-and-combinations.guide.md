## Does the order matter?

Three friends stand on the podium with gold, silver, and bronze. Three other friends share a taxi. In both cases three people are chosen from ten. But if you swap two people on the podium, somebody gets angry. If you swap two people in the taxi, nothing changes.

Ask one question before every calculation: **if I swap two of them, is it something different?**

- Yes: count the order. Permutation.
- No: do not count it. Combination.

| Order matters | Order does not matter |
| PIN code | lottery numbers |
| president and treasurer | a committee of two |
| books on a shelf | books in a bag |
| who comes 1st, 2nd, 3rd | who reaches the final |

A "combination lock" really has the wrong name. If you enter 3-1-2 instead of 1-2-3, it stays closed. It should be called a permutation lock.

## Draw empty places

You do not need a formula for permutations. Draw a line for each place, and write above it how many choices there still are.

::: Three places
? 10 runners. In how many ways can gold, silver, and bronze be given?
10 choices for gold, then 9, then 8.
= 10 × 9 × 8 = 720
:::

::: With a condition
? How many 4-digit numbers have no repeated digit and are even?
Start with the difficult places. Case 1, last digit 0: 9 × 8 × 7 = 504.
Case 2, last digit 2, 4, 6, or 8: 4 choices. First digit: not 0 and not the last one, so 8. Then 8 and 7: 4 × 8 × 8 × 7 = 1,792.
= 2,296
:::

The rule for such problems: deal with the place that has a **condition** first. And if the conditions get in each other's way, as the 0 does here, make cases and add them.

## From permutation to combination

How many taxis are possible? Start with 720. But the group Ana, Ben, Cem was counted as ABC, ACB, BAC, BCA, CAB, CBA: 6 times. So was every other group. 720 ÷ 6 = 120.

This is all that ₙCᵣ does: it counts with order, and then divides by the number of ways to arrange the r people. The 6 is 3!, so 3 × 2 × 1.

## The same letters

::: Letters that look alike
? In how many ways can you arrange the letters of BANANA?
6 letters: 6! = 720.
The three A's can swap without anybody noticing: ÷ 6.
The two N's also: ÷ 2.
= 60
:::

It is the same idea again. Count too much, and divide by what you cannot see.

## AND means times, OR means plus

::: A committee
? From 7 girls and 5 boys, choose 2 girls and 2 boys.
Girls: ₇C₂ = 21. Boys: ₅C₂ = 10.
Girls **and** boys: multiply.
= 210
:::

::: At least one
? 4 people are chosen from the same 12. How many groups contain at least one boy?
All groups: ₁₂C₄ = 495.
Without any boy: ₇C₄ = 35.
= 460
:::

"At least one" would mean 1 or 2 or 3 or 4 boys, so four calculations. The way around it is shorter: everything minus **none**.

A tempting mistake is to say: choose one boy (5 ways), and then any three of the others (₁₁C₃ = 165), 825 in all. But a group with Ben and Cem is counted twice there, once with Ben as "the boy" and once with Cem. 825 is even more than the 495 groups that exist. Compare your answer with the total!

## People who must sit together

::: Glue them together
? 6 friends sit in a row, and Mia and Leo want to sit next to each other. How many ways are there?
Glue Mia and Leo to one block. 5 things: 5! = 120.
Inside the block: Mia left or right, so × 2.
= 240
:::

And if they had a fight and must **not** sit together? 720 − 240 = 480.

## Probability

Count twice in the same way: the good results and all results.

::: Five cards
? How likely is it that five cards are all hearts?
Hearts: ₁₃C₅ = 1,287. All: ₅₂C₅ = 2,598,960.
= about 0.0005, or 1 in 2,019
:::

You may count with order or without it, but it must be the same on the top and on the bottom.

And how likely is it to win the jackpot in a lottery with 6 out of 49? ₄₉C₆ = 13,983,816, so 1 in 14 million. Imagine 14 million quarters in a row. The row is about 210 miles long, roughly the drive from New York to Boston, and exactly one of the coins is marked. You may bend down once.

## Check with a tiny example

If you are not sure whether your idea is right, make the numbers so small that you can write down every case. 2 out of 4 people: AB, AC, AD, BC, BD, CD. Six. ₄C₂ = 6. If your method gives 12, you have counted the order. This test has rescued more exam points than any formula.
