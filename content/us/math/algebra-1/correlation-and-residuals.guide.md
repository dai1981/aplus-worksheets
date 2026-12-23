## Describe a cloud with three words

A scatter plot is a cloud of dots. Describe it with three words: **direction**, **strength**, and **shape**.

!fn 0 10 0 10 1 1 1,2 2,3.2 2.5,2.4 3.5,4 4,3.3 5,5.2 6,5.4 6.5,6.6 7.5,6.9 8.5,8.4 9,7.8 3,9 | Rising, fairly thin, and straight: a strong positive linear relationship, with one outlier at (3, 9).

- Direction: does the cloud rise or fall from left to right?
- Strength: is it a thin band or a thick cloud?
- Shape: is it straight or curved?

"Weak positive linear" or "strong negative linear" is a complete description. If there is a dot far away from all the others, mention it as an outlier.

## r measures only two of the three

The number r lies between −1 and 1. Its sign is the direction. Its size, without the sign, is the strength.

| r | Description | Possible example |
| 0.95 | strong positive | height and arm length |
| 0.4 | weak positive | hours of practice and points in one game |
| 0.02 | no linear relationship | shoe number and grade in math, among adults |
| −0.6 | moderate negative | price and number of buyers |
| −0.97 | strong negative | age of a car and its value |

Which is stronger, −0.8 or 0.7? Cover the signs: 0.8 is larger, so −0.8 is stronger. A minus is not "worse". It only says that one thing goes down when the other goes up.

What r cannot see is a curve. Dots that lie perfectly on a parabola can have r = 0. So never trust r without looking at the picture. And r says nothing about how steep the line is.

## What the line promises

A line of best fit gives a prediction, not a fact. For 12 students, y = 6x + 52 describes hours of study x and test points y.

- The slope 6: for each extra hour, the line predicts 6 more points. Say "predicts" or "on average", not "you get".
- The 52: somebody who does not study at all is predicted to get 52 points.

The starting value does not always make sense. If x is the height of a person, nobody has the height 0, and then the number is only a part of the formula.

Predicting inside the range of the data is fairly safe. Far outside it is a gamble: for 20 hours this line promises 172 points on a test with 100.

## A residual is what the line missed

::: Actual minus predicted
? Emma studied 5 hours and got 88 points. Find the residual for y = 6x + 52.
Predicted: 6 × 5 + 52 = 82.
Actual minus predicted: 88 − 82 = 6.
= 6
:::

Positive: the dot is **above** the line, and Emma did better than predicted. Negative: the dot is below the line. To keep the order in mind, think of the alphabet: A for actual comes before P for predicted.

You can also go backward. If the residual is −4 and the prediction is 70, the actual value is 66.

## The residual plot is a lie detector

Now draw only the residuals: up for positive, down for negative. If the line is a good model, nothing is left but noise.

!fn 0 9 -6 6 1 2 1,2 2,-3 3,1 4,-1 5,3 6,-2 7,2 8,-2 | Random ups and downs: a line fits well.

!fn 0 9 -6 6 1 2 1,5 2,2 3,-1 4,-3 5,-3 6,-1 7,2 8,5 | A clear U: the data is curved, and a line is the wrong model.

Look for a **pattern**. A U-shape, an arch, or a fan that gets wider all say the same thing: there is something in the data that the line does not know. In the first plot there is no pattern, and that is exactly what you want. "Random" is good news here.

If two lines are compared, the better one has the smaller residuals. The line from the calculator is the one for which the squares of all residuals have the smallest sum.

## The ice cream trap

When more ice cream is sold, more people drown. The correlation is strong. Does ice cream cause drowning?

Of course not. On hot days people buy ice cream **and** go swimming. A third thing, the heat, moves both. Whenever you read that A is linked to B, go through four possible stories.

1. A really causes B.
2. B causes A. Do fire trucks cause large fires, because more of them are there?
3. Something else causes both.
4. It is a coincidence. Among thousands of pairs of numbers, some always match by accident.

A correlation cannot tell you which story is true. Only a controlled **experiment** can show a cause: divide people into groups by chance, change one thing, and compare.

::: Choose the careful sentence
? A study of 2,000 teenagers finds r = −0.5 between hours of screen time at night and hours of sleep. Which conclusion is fair?
"Screens cause bad sleep" goes too far. Perhaps those who cannot sleep pick up their phone.
"There is no connection" is wrong as well.
= Teenagers with more screen time at night tended to sleep less.
:::

"Tended to" is one of the most useful phrases in statistics. It reports the pattern without inventing a reason, and headlines leave it out surprisingly often.
