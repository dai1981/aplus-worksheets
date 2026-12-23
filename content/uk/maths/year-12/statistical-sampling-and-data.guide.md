## A spoonful of soup

To know if the soup has enough salt, you don’t have to eat the whole pot. One spoon is enough, *if you’ve stirred it*. That’s sampling: the **population** is the pot, the **sample** is the spoon, and "stirred" means **random**.

A **census** asks everybody. Exact, but expensive and slow. (In England and Wales they do it every ten years, since 1801.) And if you test how long light bulbs last, afterwards there’d be nothing left to sell.

| Method | How | Good | Bad |
| simple random | number them all, use random numbers | no bias | you need a complete list |
| systematic | every 10th, random start | quick | dangerous if there’s a pattern |
| stratified | each group in its right proportion | mirrors the population | you have to know the groups |
| quota | an interviewer fills up numbers for each group | no list | the interviewer chooses |
| opportunity | whoever’s there | easy | hardly ever representative |

The complete list is called the **sampling frame**. "Name a problem with it" is a common question: people who’ve moved, who’ve died, who are missing.

::: Stratified
? A college has 450 students in Year 12 and 350 in Year 13. A sample of 60 is needed. How many from each year?
{60//800} × 450 = 33.75. {60//800} × 350 = 26.25
= 34 and 26
:::

Check that the rounded numbers still add up to 60.

## A very expensive mistake

In 1936 an American magazine asked 2.4 *million* people who’d win the election. It said: Landon, clearly. Roosevelt won in 46 of the 48 states. George Gallup had asked only about 50,000, and he was right. What had gone wrong? The magazine had taken its addresses from phone books and car registrations. In the middle of the Depression only the better-off had these. A huge sample that is *biased* is worth less than a small random one.

## Standard deviation: how far from the middle?

The mean alone tells you little. Two classes both have an average of 60%: in one all have between 55 and 65, in the other half have 30 and half 90. Quite different lessons!

**σ = √(mean of the squares − square of the mean)**

::: A short list
? 3, 5, 5, 7, 10
Mean: 30 ÷ 5 = 6
Squares: 9 + 25 + 25 + 49 + 100 = 208. ÷ 5 = 41.6
41.6 − 36 = 5.6
= √5.6, about 2.37
:::

*"The mean of the squares minus the square of the mean."* Say it five times. It comes before the root, and it can never be negative. If it is, you’ve mixed up the two.

Why does it work? The variance is the mean of all (x − mean)². Multiply out: x² − 2 × mean × x + mean². The average of x is again the mean. So: mean of x² − 2 mean² + mean². ∎

::: Two groups together
? 10 boys: mean 14, σ = 2. 15 girls: mean 16, σ = 3. What are the mean and σ of all 25?
Σx = 140 + 240 = 380. Mean 15.2.
Σx²: 10(4 + 196) + 15(9 + 256) = 2,000 + 3,975 = 5,975
5,975 ÷ 25 − 15.2² = 239 − 231.04 = 7.96
= Mean 15.2, σ about 2.82
:::

You may never take the average of standard deviations. Go back to Σx and Σx².

## Coding

If y = {x − a//b}, then

- mean of y = {mean of x − a//b}: both steps count
- σ of y = {σ of x//b}: **the shift doesn’t matter**

If everyone gets a year older, the average age goes up by 1, but the differences between them stay.

::: Backwards
? With y = {x − 200//10} you get a mean of 4.3 and a standard deviation of 1.2. Find those of x.
Mean: 4.3 × 10 + 200
= 243 and 12
:::

## Outliers and cleaning

Two usual rules: more than 1.5 × IQR beyond the quartiles, or more than 2σ from the mean. The exam tells you which one to use.

And then? An outlier isn’t *automatically* wrong. If somebody typed 1,700 cm instead of 170, take it out. If a man really is 2.20 m tall, he stays. "Cleaning" data means looking for typing errors, gaps ("n/a", "tr" for *trace* in weather data) and impossible values. Never throw something out only because you don’t like it.

In the 1980s a satellite measured far too little ozone over the Antarctic. Its program had flagged such low values as probably faulty. It was the British Antarctic Survey, with an old instrument on the ground, that published the hole in 1985.

## The large data set

Your exam board publishes a large data set, about the weather or about cars or transport, for example. You don’t have to learn numbers by heart. But you should know: which places and years, which units (knots! oktas! mm!), what "trace" means, and roughly how large typical values are. Open it once in a spreadsheet, sort a column, draw a chart. In the exam it’ll feel like meeting somebody you know.

## Correlation

Two sets of values may rise together without one *causing* the other. And a regression line is only good **inside** your data. If you use it far outside (*extrapolation*), then a baby that grows 25 cm in its first year will be 5 metres tall at twenty.
