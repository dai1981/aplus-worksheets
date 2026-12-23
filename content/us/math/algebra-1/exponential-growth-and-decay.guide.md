## Plus every time, or times every time?

You get two job offers for the summer. Offer A: $100 in week 1, and $100 more every week. Offer B: $5 in week 1, and **double** every week.

| Week | Offer A | Offer B |
| 1 | $100 | $5 |
| 2 | $200 | $10 |
| 3 | $300 | $20 |
| 5 | $500 | $80 |
| 8 | $800 | $640 |
| 9 | $900 | $1,280 |
| 10 | $1,000 | $2,560 |

Offer A adds, so it is linear. Offer B multiplies, so it is exponential. For a long time B looks ridiculous. Then it passes A and never looks back. This happens with every growing exponential function, no matter how small it starts.

To find out which kind a table is, compare neighbors. Same **difference**: linear. Same **quotient**: exponential. But look first whether the x-values really go up by the same step.

## The one number that matters

Everything about percent growth hides in the factor. Start with 100 percent, the old amount, and add or take away.

| In words | Calculation | Factor |
| grows 6% | 100% + 6% | 1.06 |
| grows 0.5% | 100% + 0.5% | 1.005 |
| loses 15% | 100% − 15% | 0.85 |
| loses 2% | 100% − 2% | 0.98 |
| doubles | 100% + 100% | 2 |
| loses half | 100% − 50% | 0.5 |

Read it backward as well. In y = 340(0.92)^t the factor is 0.92, so 92% stays and 8% is lost each time. In y = 80(1.3)^t it grows by 30%, not by 3% and not by 130%.

!fn 0 10 0 400 1 50 100*1.15^x 300*0.8^x | Growth with the factor 1.15 and decay with the factor 0.8. The falling curve gets closer and closer to 0 but never reaches it.

## Build the model from a sentence

::: Start, factor, time
? A town has 24,000 people and grows 3% a year. How many people will live there in 5 years?
Start: 24,000. Factor: 1.03. Time: 5.
P = 24,000(1.03)^5. First the power: 1.03^5 ≈ 1.15927.
24,000 × 1.15927 ≈ 27,822.
= about 27,800 people
:::

Compare with a shortcut that is **wrong**: 5 times 3% is 15%, which gives 27,600. The difference comes from growth on top of growth. For 5 years it is small. For 40 years the shortcut gives 120%, and the true growth is about 226%.

Do not round 1.03^5 to 1.16 in the middle. The answer would jump to 27,840. Round only at the end.

## Going backward

Sometimes two values are given and you need the factor.

::: From two points
? y = a(b)^x goes through (0, 5) and (2, 45). Find the function.
For x = 0 the power is 1, so a = 5.
From x = 0 to x = 2, you multiply by b two times: 5 × b^2 = 45, so b^2 = 9.
b is positive, so b = 3.
= y = 5(3)^x
:::

If the points are (1, 24) and (2, 96), divide first: 96 ÷ 24 = 4, that is b. Then go one step back: 24 ÷ 4 = 6, that is a. So y = 6(4)^x. Note that 24 is **not** a, because it belongs to x = 1.

## Exponents that are not counted in years

A medicine loses half of its amount every 6 hours. After t hours, how many halvings happened? t ÷ 6 of them. So the exponent is {t/6}, not t.

::: Half-life
? You take 200 mg. Half is gone every 6 hours. How much is left after 24 hours?
24 ÷ 6 = 4 halvings.
200, 100, 50, 25, 12.5.
= 12.5 mg
:::

The same thing with doubling: bacteria that double every 20 minutes double 3 times in one hour, so 500 of them become 500 × 2^3 = 4,000.

## Money

With 6% interest, $1,000 becomes $1,060 after one year. In the second year you also get interest on the $60: 1,060 × 1.06 = 1,123.60. The extra $3.60 looks like nothing. After 30 years, 1,000(1.06)^30 is about $5,743, and simple interest would give only $2,800.

A famous trick for the head is the **rule of 72**: 72 divided by the percent is about the number of years until the money doubles. At 6% that is 12 years. Check: 1.06^12 ≈ 2.01. It works for debts too. A credit card with 24% interest doubles your debt in about 3 years, and that is a good thing to know before you need it.

## The mistakes to watch for

- 5(3)^2 is 5 × 9 = 45. It is not 15^2.
- A loss of 15% and then a gain of 15% does not bring you back: 0.85 × 1.15 = 0.9775.
- "Decreased **by** 30%" has the factor 0.7. "Decreased **to** 30%" has the factor 0.3.
