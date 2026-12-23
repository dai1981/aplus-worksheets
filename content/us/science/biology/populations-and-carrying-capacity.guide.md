## 29 reindeer

In 1944 the U.S. Coast Guard brought 29 reindeer to St. Matthew Island in Alaska. There were no wolves and plenty of lichen. In 1963 there were about 6,000. Three years later: 42. What went wrong can be told with a few numbers, and these numbers also help to protect fish, whales, and forests.

## Keep the books

A population changes in only four ways.

**change = (births + immigration) − (deaths + emigration)**

::: One year
? A lake has 800 geese. In a year there are 210 births, 160 deaths, 40 arrive, and 65 leave. What is the new size and the growth rate?
In: 210 + 40 = 250. Out: 160 + 65 = 225. 250 − 225 = 25
800 + 25 = 825. 25 ÷ 800 ≈ 0.031
= 825 geese, a growth of about 3%
:::

## Two shapes of growth

!draw 360 220 ; - 26,16 26,176 K 2.5 ; - 26,176 170,176 K 2.5 ; c R 4 "M26 170Q110 168 136 90T156 20" ; t 86 40 "J" 26 R ; t 98 202 "exponential" 14 R ; - 206,16 206,176 K 2.5 ; - 206,176 350,176 K 2.5 ; ~ 206,56 350,56 B 2.5 ; c G 4 "M206 170Q250 168 268 116T336 58L350 57" ; t 246 48 "K" 16 B ; t 278 202 "logistic" 14 G ; t 316 90 "S" 26 G | Without limits, and with a limit K, the carrying capacity.

**Exponential (J):** the more there are, the more are born. It happens only for a short time: bacteria in fresh broth, a species in a new area.

::: Doubling
? 500 bacteria double every 30 minutes. How many are there after 4 hours?
4 h = 8 doublings. 2^8 = 256. 500 × 256 = 128,000
= 128,000
:::

**Logistic (S):** growth slows down as food, space, or nest sites run short, and stops at the **carrying capacity K**. In the middle of the curve, at about half of K, the population grows fastest.

::: Read K from data
? Year 1: 40, year 3: 150, year 5: 420, year 7: 610, year 9: 655, year 11: 648, year 13: 652. Estimate K.
The numbers stay around one value at the end.
= About 650
:::

::: Fishing
? K for a fish population is 10,000 tons. At which size should it be kept to allow the largest catch year after year?
Growth is fastest at about half of K.
= At about 5,000 tons
:::

If a population shoots over K, it eats up its own base. That lowers K itself. That is what the reindeer did: the lichen was gone, and it grows only a few millimeters a year.

## What limits a population?

| Density-**dependent** | Density-**independent** |
| works more strongly when it is crowded | hits every density alike |
| food, water, space, disease, parasites, predators | frost, fire, flood, drought, pollution |

The test question: *Does it matter how many there are?*

::: Sort them
? (a) A virus spreads in a colony of bats. (b) A hurricane tears down nests. (c) Owls have fewer eggs when mice are rare. (d) A late frost kills butterflies.
= (a) dependent, (b) independent, (c) dependent, (d) independent
:::

On St. Matthew both came together: no food left, *and* a very hard winter.

## Count without counting all

**Quadrats** for things that stay in place.

::: Clams
? In 5 squares of 1 m² there are 12, 8, 15, 9, and 11 clams. The beach has 2,000 m². Estimate the total.
12 + 8 + 15 + 9 + 11 = 55. 55 ÷ 5 = 11 per m². 11 × 2,000 = 22,000
= About 22,000
:::

Squares must be chosen **at random**. If you put them only where you see many clams, the estimate is too high.

**Mark and recapture** for animals that move. The idea is a proportion: the share of marked ones in the second catch is about the same as in the whole population.

marked in 2nd catch ÷ 2nd catch = marked in all ÷ N

::: Turtles
? 60 turtles are marked and released. Later 80 are caught, 15 of them marked. How many are there?
N = 60 × 80 ÷ 15 = 4,800 ÷ 15 = 320
= About 320
:::

::: What goes wrong?
? The marks fall off some turtles. Is the estimate too high or too low?
Fewer marked ones in the second catch → you divide by a smaller number.
= Too high
:::

## Scale matters

The carrying capacity is not a fixed number of nature. It depends on **what** you look at and **how large** the area is.

| Scale | K for deer depends on |
| one forest | shrubs, winter cover |
| a county | roads, fields, hunting |
| a continent | climate, spread of cities |

And it can change: irrigation raises it, a drought lowers it.

## Biodiversity: more than one species

Larger areas hold more species. A rough rule: ten times the area, about **twice** as many species.

| Island | Area (km²) | Reptile species |
| A | 10 | 5 |
| B | 100 | 11 |
| C | 1,000 | 24 |
| D | 10,000 | 50 |

::: Use the pattern
? 90% of a rain forest is cut down. About what share of the species may be lost in the end?
{1/10} of the area is left → about half of the species
= About 50%
:::

This is why the *size* of parks matters, and not only their number.

## Model it

In a spreadsheet: start with N = 10, r = 0.5, K = 1,000. Each row: next N = N + r × N × (1 − N ÷ K).

::: First step
? Calculate the second value. And how large is the growth when N = 1,000?
10 + 0.5 × 10 × (1 − 0.01) = 10 + 4.95 = 14.95
For N = 1,000 the bracket is 1 − 1 = 0
= About 15, and zero growth at K
:::

Change r to 2.6 and look at the graph: the population jumps up and down without rest. Such wild swings are found in some insects. Then **revise**: which real factor is missing in your model? Seasons, predators, chance? Add one and compare again with field data. That is exactly what the standard asks for.
