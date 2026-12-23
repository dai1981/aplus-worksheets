## The cod that did not come back

For 500 years the waters off Newfoundland seemed to have no end of fish. In 1497 sailors told that you could catch cod with baskets. In the 1960s giant factory ships with sonar came: 800,000 tons in one year. In 1992 the stock had shrunk to 1%. Canada closed the fishery "for two years". 30,000 people lost their jobs overnight. The ban lasted 32 years. This story could have been *calculated* beforehand. You can do it with a simple table.

## The model: a savings account that swims

next year = stock + growth − catch

How large is the growth? Few fish have few young. But too many get in each other's way. So:

growth = r × N × (1 − N ÷ K)

- N = stock, K = the most the sea can feed, r = growth rate

!draw 360 200 ; - 40,14 40,150 K 2.5 ; - 40,150 346,150 K 2.5 ; c G 5 "M40 150Q190 -90 340 150" ; ~ 190,34 190,150 S 2 ; ~ 40,30 190,30 S 2 ; t 40 170 "0" 13 ; t 190 170 "half of K" 13 ; t 334 170 "K" 13 ; t 190 192 "stock" 13 ; t 190 24 "most growth" 13 G ; t 20 26 "max" 12 | A half-full sea grows the fastest.

::: The largest safe catch
? K = 1,000 (thousand tons), r = 0.4. Growth at N = 500, 200, 900?
0.4 × 500 × 0.5 = 100. 0.4 × 200 × 0.8 = 64. 0.4 × 900 × 0.1 = 36
= 100, 64, 36. The maximum of 100 is reached at half of K.
:::

## Simulate

Start: N = 1,000. In a spreadsheet: `=A2 + 0.4*A2*(1-A2/1000) - catch`

| Year | catch 80 | catch 110 |
| 0 | 1,000 | 1,000 |
| 1 | 920 | 890 |
| 2 | 869 | 819 |
| 3 | 835 | 768 |
| 10 | about 745 | about 600 |
| 20 | about 727, **stable** | about 490 |
| 30 | about 724 | about 370 |
| 40 | about 724 | **0** |

::: Check year 1 to 2 for a catch of 80
? N = 920.
0.4 × 920 × 0.08 ≈ 29. 920 + 29 − 80 = 869
= 869. Correct.
:::

::: The dangerous thing
? With 110 the fishermen catch the same as ever for more than 35 years. What do they notice? When is it too late?
= At first nothing, because the catch stays equal. But below N = 500 the growth gets smaller with each year, and the crash becomes faster and faster. Watch the *stock* and not the catch.
:::

::: A smarter rule
? Instead of a fixed amount, take 15% of the stock each year. Where does it settle?
0.4 × (1 − N ÷ 1,000) = 0.15, 1 − N ÷ 1,000 = 0.375
= At N = 625, catch 94 per year. If the stock falls, the catch falls by itself: a stabilizing feedback.
:::

## Add people and species

The standard asks for the *relationship* between three things: management, people, biodiversity. Two more columns:

- jobs = catch × 40
- seals = 0.05 × N (they eat the fish)

| Strategy | Fish after 40 years | Jobs | Seals |
| 110 fixed | 0 | 0 | 0 |
| 80 fixed | 724 | 3,200 | 36 |
| 15% | 625 | 3,750 | 31 |
| no fishing | 1,000 | 0 | 50 |

::: Compare
? Which strategy is best for people *in the long run*? For seals? Is there a compromise?
= People: 15% (3,750 jobs, and they last). Seals: no fishing. A compromise would be 10%: N = 750, catch 75, 3,000 jobs, 37 seals.
:::

## Growing populations

**Rule of 70:** doubling time ≈ 70 ÷ percent per year.

::: Water for a city
? 600,000 people, +2% per year, 300 L per person per day. The reservoir can deliver 300 million L per day. When is it no longer enough?
Today 180 million L. 300 ÷ 180 ≈ 1.67. 1.02^26 ≈ 1.67
= In about 26 years. If each person uses 20% less, it lasts 11 years longer.
:::

**impact = people × consumption × technology.** All three can be changed. In New York City the use of water fell by about a third since 1980, although the city grew: leaks were repaired, toilets replaced.

## Refine a technical solution

percent reduction = (before − after) ÷ before × 100

::: A wildlife crossing
? 48 accidents with deer per year before, 7 after.
41 ÷ 48 ≈ 0.85
= 85% less
:::

| Problem | Solution | Its own weak point |
| exhaust gases | catalytic converter | needs platinum, does not reduce CO₂ |
| fertilizer in rivers | strip of plants on the bank | takes land from the farmer |
| bycatch of turtles | net with an exit | some fish escape, too |
| birds at wind turbines | one blade painted black | still being tested |
| plastic in rivers | floating barrier | does not catch tiny pieces |

::: Refine the turtle net
? Grid distance 10 cm: 97% of the turtles get out, 12% of the shrimp get lost. Fishermen tie the exit shut. With a new flap: 97% and 3%. What does this teach?
= A solution must also work for the people who use it. The *constraint* "little loss" was as important as the goal.
:::

::: One step at a time
? A stream has 40 mg/L of nitrate. A 5 m strip of plants reduces it by 40%, a 10 m strip by 65%, 20 m by 75%. The goal is 15 mg/L. Which width?
40 × 0.60 = 24. 40 × 0.35 = 14
= 10 m. Twice as much land for only 10 points more would hardly pay.
:::

## Good news with data

- The **ozone layer** is recovering, since 1987 all countries agreed to give up CFCs.
- **Bald eagles:** 417 pairs in 1963, more than 71,000 in 2019, after DDT was banned.
- **Sulfur dioxide** in the US: more than 90% less since 1980 (scrubbers, less coal).

What do they have in common? Someone measured, a rule was made, technology helped, and results were checked.

## Pitfalls

- "Before − after" is not yet a percentage.
- Two reductions of 50% are not 100% but 75%.
- A model is no oracle. Change r by ±20% and look: if the result turns upside down, leave a margin for safety.

