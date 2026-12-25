## Adding without adding

The story goes that the boy Gauss was told to add 1 to 100 and had the answer at once: 1 + 100, 2 + 99, 3 + 98, … Fifty pairs of 101. This idea proves the first formula of the chapter.

::: Sum of an AP, proved
? S = a + (a + d) + … + (l − d) + l with n terms
Write it backwards below: S = l + (l − d) + … + (a + d) + a
Each column adds up to a + l, and there are n columns: 2S = n(a + l)
= S = {n//2}(a + l) = {n//2}(2a + (n − 1)d)
:::

::: Sum of a GP, proved
? S = a + ar + ar^2 + … + ar^(n − 1)
Multiply by r: rS = ar + ar^2 + … + ar^n
Subtract. Nearly everything disappears: S − rS = a − ar^n
= S = {a(1 − r^n)//1 − r}, r not 1
:::

If |r| < 1, then r^n goes to 0 as n grows, and what is left is S_∞ = {a//1 − r}. For |r| ≥ 1 there is no sum to infinity (unless a = 0).

## Sums and terms

S_n is the sum of the first n terms. So the nth term is the last thing that was added:

**u_n = S_n − S_(n − 1)** for n ≥ 2, and u_1 = S_1

::: From the sum to the terms
? S_n = 3n^2 + 5n. Show that the terms form an AP.
u_n = 3n^2 + 5n − 3(n − 1)^2 − 5(n − 1) = 6n + 2
u_1 = 8, and it fits.
u_n − u_(n − 1) = 6, a constant
= AP with first term 8 and common difference 6
:::

"Show that it is an AP" needs u_n − u_(n − 1) for **general** n. For a GP it is {u_n//u_(n − 1)}. Three numerical terms prove nothing.

## Sigma

Σ (from r = 3 to 8) means: put in r = 3, 4, …, 8 and add. The number of terms is 8 − 3 + 1 = 6. Forgetting the +1 is a classic.

- Σ(u_r + v_r) = Σu_r + Σv_r and Σ k u_r = k Σu_r
- Σ of a constant c over n terms is nc
- Σ from 5 to 20 = S_20 − S_4 (not S_5)

::: Split it
? Find Σ (2^r + 3r − 1) for r = 1 to 10.
GP: 2 + 4 + … + 1024 = 2046
AP: 3 × 55 = 165. Constants: −10
= 2201
:::

## Limits and recurrence

A sequence given by u_(n + 1) = 0.5u_n + 3 and u_1 = 10 runs 10, 8, 7, 6.5, … **If** it converges to L, then L = 0.5L + 3, so L = 6. The GC shows it in the table mode. Without the "if" the argument is worthless: u_(n + 1) = 2u_n − 3 also has a solution L = 3, yet started at 10 it explodes.

## Money

Here most students stumble over the order: interest first, or payment first?

::: Loan
? Mr Tan borrows $20 000 on 1 January. On the last day of each month 0.5% interest is added, then he pays $400. What does he owe after n months, and when is he done?
After 1 month: 20 000(1.005) − 400
After 2: 20 000(1.005)^2 − 400(1.005) − 400
After n: 20 000(1.005)^n − 400 × {1.005^n − 1//0.005}
= 80 000 − 60 000(1.005)^n
Zero for 1.005^n = {4/3}: n = {ln (4/3)//ln 1.005} = 57.7
= in the 58th month
:::

Write three lines without calculating anything. The pattern of a GP then becomes visible. If you calculate decimals too soon, it disappears.

::: Bouncing ball
? A ball falls from 2 m and each time bounces to 70% of the height before. Which way does it travel altogether?
2 + 2(1.4 + 0.98 + …) = 2 + 2 × {1.4//1 − 0.7}
= 11.3 m (3 s.f.)
:::

The first fall counts once, all other heights twice.

## An AP inside a GP

"The 1st, 4th and 13th terms of an AP (d not 0) are consecutive terms of a GP." Translate: (a + 3d)^2 = a(a + 12d). So 6ad + 9d^2 = 12ad, 9d = 6a, a = 1.5d. The ratio is {4.5d//1.5d} = 3. A small equation, no trick.

## Common mistakes

1. "ln" of both sides with an inequality: dividing by ln 0.8, which is negative, turns the sign
2. n − 1 and n mixed up
3. Not rounded in the sense of the text: 57.7 months means the 58th payment

## Check yourself

1. S_n = 2^(n + 1) − 2. Find u_n.
2. For which x does 1 + 2x + 4x^2 + … converge, and to what?
3. How many terms of 5 + 8 + 11 + … are needed for a sum greater than 1000?
4. Find Σ r for r = 21 to 60.

*(1: 2^n. 2: |x| < {1/2}, {1//1 − 2x}. 3: 25. 4: 1620)*
