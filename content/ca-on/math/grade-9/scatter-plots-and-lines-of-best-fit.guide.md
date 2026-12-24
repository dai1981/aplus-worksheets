## A cloud with a message

You collect two numbers for each thing: the age and the price of 20 used cars. Each car gets one point. Then step back and squint. Does the cloud have a direction?

!fn 0 10 0 40 1 5 ~36-3*x .,1,34 .,2,29 .,2,32 .,3,26 .,4,25 .,5,20 .,6,19 .,7,14 .,8,13 .,9,8 | Age in years (across), price in thousands of dollars (up). Older cars cost less.

| What you see | Name |
| up to the right | positive correlation |
| down to the right | negative correlation |
| close to a line | strong |
| wide cloud | weak |
| like spilled pepper | no correlation |

The number for it is called r. It lies between −1 and 1. Near 1 or −1: strong. Near 0: nothing (or at least nothing *straight*).

## The line of best fit

It goes through the *middle* of the cloud. Some points are above, about as many below. It doesn't need to hit a single point. And it's not "first point to last point": if just one of them is odd, your line is, too.

::: Read the line
? The line in the picture is P = −3a + 36. What do the numbers mean?
36: a new car costs about $36 000
−3: each year it loses about $3000
= a car of 5 years: about $21 000
:::

## Inside or outside?

- **Interpolation:** you guess *between* your data. 5 or 6 years? Quite safe.
- **Extrapolation:** you guess *beyond* it. 15 years?

::: Too far
? P = −3 × 15 + 36
= −9, so minus $9000
:::

Does the dealer pay you to take it away? No. The line simply isn't true out there. An old car still has some value, and a very old one becomes a collector's item. Always say where your data ends.

## The outlier

A 9-year-old car for $38 000? Look at it before you delete it. It might be a typo (3800?), or a rare sports car. Calculate with and without it. If the line changes a lot, say so in your report.

## Correlation isn't cause

Cities with more hospitals have more sick people. Children with bigger feet read better. Both are true! But hospitals don't make you sick, and shoes don't teach reading. (Bigger cities have more of everything. Bigger feet belong to older children.)

So ask three questions:

1. Could A cause B?
2. Could B cause A?
3. Is there a C behind both?

Only an *experiment* can really show cause: change one thing, leave everything else as it is.

## Real numbers from real places

Statistics Canada, the City of Toronto's open data page and Environment Canada have thousands of free tables. A small project:

1. Choose two columns that *could* go together: latitude of ten Ontario towns and their average January temperature.
2. Make the graph in a spreadsheet and add a trend line.
3. Write down the equation. What does the slope mean? ("Per degree north, it's about ... colder.")
4. Predict for a town that isn't in your table. Look it up. How far off were you?

Which towns don't fit? Perhaps they're beside one of the Great Lakes. Now your outlier has a story.

## For grown-ups in Ontario

D1.3 in MTH1W has students make scatter plots *with technology* and describe the relationship "using correlation coefficients and lines of best fit, as appropriate." D2 is about mathematical modelling: question, data, model, *test it*. The last step is the most often forgotten. So the question at the supper table is, "And does it hold for the next one?"
