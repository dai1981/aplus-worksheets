## How old is a dugout boat?

Now and then a wooden boat hollowed out of a single tree is found in an Irish bog or lake. Nobody wrote a date on it. But the wood itself carries a clock.

While a tree is alive it takes in a little radioactive carbon, carbon-14. When it is felled, no more comes in, and what is there slowly disappears. **Half** of it goes every 5,730 years, whatever the amount.

After one half-life there is a half, after two a quarter, after three an eighth. For a time t in years the fraction left is

F = ({1/2})^(t//5730)

::: Dating the wood
? A laboratory finds that 58% of the carbon-14 is left. Estimate the age.
F is 0.58, so 0.5^(t//5730) must equal 0.58.
Take logs of both sides: log 0.58 = (t//5730) × log 0.5
t = 5730 × log 0.58 ÷ log 0.5, and the quotient is about 0.786
= about 4,500 years
:::

That is about the age of the Great Pyramid in Egypt. In Ireland it is the end of the Stone Age.

## Adding or multiplying?

This one question sorts nearly everything on the page.

| Each step… | Type | Formula | Example |
| the same amount is added | linear | y = a + bx | €50 saved each month |
| the same **factor** multiplies | exponential | y = a × b^x | 3% interest each year |

To test a table with equal steps in x, subtract neighbours, then divide neighbours. Equal differences mean linear. Equal quotients mean exponential.

The a is the value at the start. The b is the factor for one step.

| Change | b |
| grows by 6% | 1.06 |
| falls by 6% | 0.94 |
| doubles | 2 |
| falls to a third | {1/3} |

**The factor is what you have afterwards, not the change.** Writing 0.06 for a fall of 6% would leave almost nothing.

## Percentages do not add up

A town grows by 10% a year for three years. That is not 30%. 1.1 × 1.1 × 1.1 is 1.331, so it has grown by 33.1%.

A share falls by 50% and then rises by 50%. Are you back where you started? 0.5 × 1.5 is 0.75. You have lost a quarter. The rise worked on a smaller amount.

::: Find the yearly factor
? A van bought for €24,000 is worth €12,288 three years later. By what percentage did it fall each year, if the percentage was always the same?
24000 × b^3 = 12288
b^3 = 0.512
b is the cube root, 0.8
= It lost 20% a year
:::

The Leaving Certificate calls this the reducing balance method. In the *Formulae and Tables* booklet it is F = P(1 − i)^t, and compound interest is F = P(1 + i)^t. They are one formula with a different sign.

## Solving for the time

If the unknown is in the power, logs bring it down.

::: How long until…?
? €5,000 grows at 2.5% a year. After how many whole years is there more than €7,000?
1.025^t > 1.4
t > log 1.4 ÷ log 1.025, about 13.6
= After 14 years
:::

Check both sides of the answer: 13 years give about €6,893 and 14 years about €7,065. Rounding 13.6 to the nearest whole number happens to work here, but 13.2 would also have to go up.

If you have not met logs yet, use trial and improvement with your calculator. You will get the same whole number of years.

## Where the model stops

Nothing doubles for ever. Rabbits run out of grass, a video runs out of people who have not seen it. An exponential model is good for a **while**, and part of a good answer is to say so. With decay it is the other way round: the formula never reaches zero, but a real sample of atoms does in the end.

The dating method has limits too. After about 50,000 years so little carbon-14 is left that it cannot be measured properly. It is of no use for dinosaurs.

## Check yourself

1. Is 3, 6, 12, 24 linear or exponential? Give its formula, starting at x = 0.
2. A cup of tea is 60 °C above room temperature and the difference falls by 10% a minute. What is it after 5 minutes?
3. A price rises by 25%. By what percentage must it fall to get back to where it was?

*Answers: 1. Exponential, 3 times 2 to the x. 2. 60 × 0.59, about 35 °C above. 3. 20%, since 1.25 × 0.8 is 1.*
