## The rule of 72

How long does it take for money to double? There is a trick for your head that bankers have used for hundreds of years. **Divide 72 by the interest rate.** At 6% it takes about 72 ÷ 6 = 12 years. At 2% about 36 years.

::: Is it true?
? 6% for 12 years
1.06^12
= 2.012, so double and a tiny bit more
:::

It works for debts too. On a credit card with 24%, what you owe doubles in about 3 years if you pay nothing.

## One formula

**F = P(1 + i)^t**

You find it in the *Formulae and Tables* booklet. F is the final value, P is what you begin with (the principal), i is the rate as a decimal, and t is the number of years.

::: Straight to the end
? €2,000 at 3.5% for 3 years
2,000 × 1.035^3
= €2,217.44
? How much of that is interest?
2,217.44 − 2,000
= €217.44
:::

The power goes only with the bracket. Type 1.035^3 first and then multiply by 2,000. If you type 2,000 × 1.035 and cube *that*, you get billions.

## Why does it grow faster and faster?

| Year | Interest for that year (€1,000 at 10%) | Balance |
| 1 | 100 | 1,100 |
| 2 | 110 | 1,210 |
| 3 | 121 | 1,331 |

The interest also gets interest. The second column is a geometric sequence itself.

::: When the rate changes, go year by year
? €5,000. 2% in the first year and 4% in the second
5,000 × 1.02 × 1.04
= €5,304
? And not 6% of 5,000, which would be
= €300 and €4 short
:::

::: When you take money out
? €3,000 at 5%. After a year you take out €650. How much is there after two years?
3,000 × 1.05 = 3,150. Then 3,150 − 650 = 2,500
2,500 × 1.05
= €2,625. Here the formula alone does not help you.
:::

## Going down

A new car loses value each year. This is **depreciation**.

::: 20% a year
? €24,000 after 3 years
Keep 80%: 24,000 × 0.8^3
= €12,288
:::

It does *not* lose 60%. In the second year it loses 20% of what is left. It lost 48.8%. And after 5 years the car is not worth 0, although 5 × 20 is 100.

## Find the rate

::: Backwards with a root
? €500 has become €540.80 in two years. What was the rate?
540.80 ÷ 500 = 1.0816
The multiplier times itself is 1.0816. √1.0816 = 1.04
= 4%
:::

::: Find the start
? After 2 years at 5% there is €882 in the account.
882 ÷ 1.05^2, and 1.05^2 is 1.1025
= €800
:::

## More than money

::: A town
? 12,000 people, growing by 1.5% a year. After 10 years?
12,000 × 1.015^10
= about 13,926
:::

::: Medicine
? 200 mg are in the blood. Every hour the body breaks down 30% of what is there. After 4 hours?
200 × 0.7^4
= about 48 mg
:::

That is why it says "every 6 hours" on some packets and "once a day" on others.

## Compare fairly

Bank X gives 4% simple interest. Bank Y gives 3.9% compound. You leave €1,000 there for 3 years. *X: €120. Y: 1,000 × 1.039^3, about 1,121.62, so €121.62. Y is better, though its number is smaller.*

Then there is a tax on interest, called DIRT, that the bank takes off before you see it. And if prices go up by 3% a year, €1,000 that grows by 3% will buy exactly what it bought before. Growing is not always getting richer.

## Check yourself

1. The multiplier for a loss of 12.5%? *0.875*
2. €4,000 at 2.5% compound for 2 years *€4,202.50*
3. A phone for €900 loses 30% a year. Its value after 2 years? *€441*
4. How long until money doubles at 9%, more or less? *About 8 years*
5. Something grows by 10% and then falls by 10%. *1.1 × 0.9 = 0.99. It is 1% lower.*
