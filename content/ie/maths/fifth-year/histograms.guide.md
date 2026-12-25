## A bar that tells lies

A class records its daily screen time and draws one bar for each group.

| Minutes | Students |
| 0 to 30 | 12 |
| 30 to 60 | 18 |
| 60 to 120 | 24 |
| 120 to 240 | 24 |

If the heights are 12, 18, 24 and 24, the last group looks like the biggest part of the picture. It is also four times as **wide** as the first. Your eye takes in the area, and the area shouts “most of us are glued to a screen for hours”. The table does not say that.

The cure is to let the **area** stand for the students, not the height.

## Frequency density

Height of the bar = frequency ÷ class width. That is how many students there are for each minute.

| Minutes | Students | Width | Density |
| 0 to 30 | 12 | 30 | 0.4 |
| 30 to 60 | 18 | 30 | 0.6 |
| 60 to 120 | 24 | 60 | 0.4 |
| 120 to 240 | 24 | 120 | 0.2 |

!draw 380 220 ; r 50 80 37.5 100 H+G 0 ; r 87.5 30 37.5 150 H+G 0 ; r 125 80 75 100 H+G 0 ; r 200 130 150 50 H+G 0 ; - 50,180 365,180 K 2 ; - 50,180 50,15 K 2 ; t 50 197 "0" 12 ; t 87.5 197 "30" 12 ; t 125 197 "60" 12 ; t 200 197 "120" 12 ; t 350 197 "240" 12 ; t 30 134 "0.2" 12 ; t 30 84 "0.4" 12 ; t 30 34 "0.6" 12 ; t 68.75 134 "12" 14 ; t 106.25 110 "18" 14 ; t 162.5 134 "24" 14 ; t 275 160 "24" 14 ; t 200 215 "minutes" 12 | Equal areas for the two groups of 24

The two groups of 24 now have bars of the same area, one tall and one long. The busiest stretch is 30 to 60 minutes, and you can see it.

::: Backwards from the picture
? A bar covers 15 to 40 minutes and has a density of 1.2. How many students does it stand for?
Width: 40 − 15 = 25
Area: 25 × 1.2
= 30 students
:::

Reading 1.2 off the axis and stopping there is the most frequent mistake. If the vertical axis says “density”, the number of people is always **width times height**.

## If there is no scale

Sometimes only one bar is explained. Then find out what one small square is worth.

::: Counting squares
? The bar for 10 to 20 minutes is 6 squares tall and stands for 18 people. The bar for 20 to 50 minutes is 4 squares tall. How many people is that?
First bar: 10 minutes wide, so 60 “minute-squares” for 18 people.
Second bar: 30 × 4 = 120, twice as much
= 36 people
:::

## Half a bar

How many students spend less than 90 minutes? Add the first two bars, 12 + 18, and half of the third: 42. That supposes the 24 students are spread evenly over their hour. They may not be, so call it an **estimate**.

::: Estimate the mean
? Estimate the mean screen time of the 78 students.
Take the middle of each class: 15, 45, 90, 180
15 × 12 + 45 × 18 + 90 × 24 + 180 × 24 = 7470
7470 ÷ 78
= about 96 minutes
:::

The median is the 39th or 40th student, in the third class, at a little over 80 minutes. The mean is higher, because the long tail on the right pulls it up. That shape is called **skewed to the right**. Incomes and house prices look like that too, and it is why reports about them usually quote the median.

## Bar chart or histogram?

| Bar chart | Histogram |
| categories: bus, car, bicycle | numbers on a continuous scale |
| gaps between the bars | no gaps |
| order can be changed | order is fixed |
| height counts | area counts |

## In Ireland

In the Leaving Certificate the classes nearly always have **equal** widths. Then all bars share the same width, height and area tell the same story, and the vertical axis can simply show the frequency. Unequal classes are not required, but they are all around you. The Central Statistics Office has to give a last age group such as “85 and over”, and anyone who draws that carelessly will mislead people.

What you are asked for is the reading: describe the shape, the centre and the spread. Is it symmetrical, skewed left or skewed right? Does it look like a normal curve?

## Check yourself

1. A class from 50 to 70 has 9 people. What is its density?
2. What is the total area of a density histogram for 78 people?
3. The marks in a very easy test are drawn as a histogram. On which side is the tail?

*Answers: 1. 0.45. 2. 78. 3. On the left: most marks are high and a few trail down, so it is skewed to the left.*
