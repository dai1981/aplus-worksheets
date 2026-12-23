## Keeling's staircase

In 1958 Charles Keeling carried a measuring device up a volcano in Hawaii, to 3,400 m, far away from cars and forests. He wanted to know how much CO₂ there is in clean air. After two years he saw two things in his zigzag line: *the Earth breathes*, down in the northern summer, up in winter. And *each year the line starts a little higher*. The money for the project was cut several times. He went on anyway. Today it is one of the most important curves in science.

| Year | 1960 | 1980 | 2000 | 2010 | 2020 |
| ppm | 317 | 339 | 370 | 390 | 414 |

::: Is the rise getting faster?
? Compare 1960 to 1980 with 2000 to 2020, per year.
(339 − 317) ÷ 20 = 1.1. (414 − 370) ÷ 20 = 2.2
= 1.1 and 2.2 ppm per year. It has doubled.
:::

::: Why does it zigzag?
= In summer the plants of the north take up CO₂. In fall and winter leaves rot. There is more land in the north, so its seasons decide.
:::

## The accounts

**1 Gt = 1 billion tons of carbon.** (Only the C is counted. 1 t of C = 3.67 t of CO₂)

| Reservoir | Gt C |
| limestone and other rocks | more than 60,000,000 |
| deep ocean | 37,000 |
| soil | 1,700 |
| permafrost | 1,400 |
| known fossil fuels | about 1,000 |
| surface ocean | 900 |
| **air** | **880** |
| plants | 450 |

::: What stands out?
? What percent of the "active" carbon in air, plants, soil, and ocean (about 41,000) is in the air? Why is it so sensitive?
880 ÷ 41,000 ≈ 0.021
= About 2%. In a small purse 10 dollars more are noticed at once.
:::

## The flows

!draw 360 250 ; r 0 176 180 40 #a88a66+N ; r 180 176 180 40 #6fa8cf+B ; r 110 6 140 44 #e6eff5+B ; t 180 24 "air: 880" 15 ; t 180 42 "+ 5.2 each year" 13 R ; > 40,60 40,168 G "123" 9 ; > 78,168 78,60 G "120" 9 ; > 128,168 128,60 R "11" 7 ; > 238,60 238,168 B "80" 8 ; > 290,168 290,60 B "77" 8 ; t 66 202 "plants, soil" 13 W ; t 144 202 "fossil" 13 W ; t 270 202 "ocean" 14 W ; t 180 238 "Gt of carbon per year, rounded" 13 | Nature gives and takes almost equal amounts. The small red arrow has no partner.

::: The budget
? Fossil fuels 9.9, cutting forests 1.1. Ocean takes up 2.8, land 3.0. How much stays in the air? How many ppm is that (2.12 Gt = 1 ppm)? What share?
11.0 − 2.8 − 3.0 = 5.2. 5.2 ÷ 2.12 ≈ 2.5. 5.2 ÷ 11.0 ≈ 0.47
= 5.2 Gt, 2.5 ppm, about half
:::

::: "Nature emits 20 times more than we do!"
? 120 + 77 = 197 Gt against 11. Why is this argument misleading?
= Nature also takes back 123 + 80 = 203. It is a *sink*. Ours is the extra amount, year after year.
:::

## How do we know that it is from us?

1. **The bill:** we know how much coal, oil, and gas is sold.
2. **C-14:** fossil carbon is so old that it contains none. The share of C-14 in the air falls.
3. **Oxygen** falls slightly, in the right amount for burning.
4. The ocean gets *more* CO₂, not less. So it is not the source.

## Fast and slow

| Loop | Time |
| breathing, photosynthesis | days to years |
| surface ocean – air | about a year |
| deep ocean | 1,000 years |
| weathering, limestone, volcanoes | millions of years |

::: How fast do we use it up?
? It took about 300 million years to store the 500 Gt that have been burned since 1850. How much per year was stored on average, and how much do we burn now?
500 × 10⁹ t ÷ (3 × 10⁸) ≈ 1,700 t. Now 9.9 × 10⁹ t
= About 6 million times faster
:::

Volcanoes, by the way, emit about 0.1 Gt of C per year, 1% of our amount.

## The ocean gets more acidic

CO₂ + H₂O → H⁺ + HCO₃⁻. The additional H⁺ catches carbonate (CO₃²⁻), which corals and mussels need for their shells.

::: What does 0.1 mean?
? pH fell from 8.2 to 8.1. By what factor did H⁺ rise?
10^(0.1) ≈ 1.26
= 26% more. The scale is logarithmic. (The water is still basic, but it is becoming *less* so.)
:::

## Build the model on the computer

A spreadsheet with four accounts. Values for the start (2020): air 880, land 2,150, ocean 38,000, fossil 1,000.

1. fossil → air: E = 10 (+ 1 from land)
2. air → ocean: 0.0096 × (air − 590)
3. air → land: 0.0103 × (air − 590)
4. New value = old value + in − out. One row = one year.
5. ppm = air ÷ 2.12

(590 Gt was the value before industry, 280 ppm.)

::: Check the first row
? Uptake by ocean and land?
290 × 0.0096 ≈ 2.8. 290 × 0.0103 ≈ 3.0
= 2.8 and 3.0. It agrees with the measurement.
:::

Now try out scenarios:

| Scenario | Air in 2050 (ppm) |
| emissions grow by 1% per year | about 490 |
| constant at 11 Gt | about 470 |
| falling evenly to 0 in 2050 (it even drops a little at the end) | about 405 |

::: The key insight
? In the middle scenario the emissions do not rise. Why does the CO₂ value still rise?
= As in a bathtub: as long as more flows in than out, the level rises. To stop the rise, constant is not enough. The emissions must fall by more than half, and in the long run to about zero.
:::

::: Limits of the model
? Name two things that our simple model does not consider.
= Warm water takes up less CO₂; permafrost can thaw; forests can burn or be saturated (feedbacks)
:::

**A test:** the four accounts together must keep the same sum in each row. Carbon is moved and never made.
