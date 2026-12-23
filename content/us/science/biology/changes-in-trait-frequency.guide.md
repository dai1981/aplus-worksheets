## Evolution is a change in percentages

"The mice became dark." What does this mean in numbers? In year 0, 5% of the mice had the dark allele. After 100 generations 95% had it. No mouse became darker. A **percentage** went up. Whoever can calculate with shares can measure evolution. This page shows how.

## Compare rates, not counts

A classic trap: groups of different size.

| Mice released on dark rock | Released | Recaptured |
| dark | 120 | 54 |
| light | 400 | 88 |

::: Who survives better?
? More light mice came back (88) than dark ones (54). Does this mean that light fur is an advantage?
Dark: 54 ÷ 120 = 0.45. Light: 88 ÷ 400 = 0.22
= No. 45% of the dark ones survived and only 22% of the light ones.
:::

**Relative fitness:** set the best group to 1 and compare. Light: 0.22 ÷ 0.45 ≈ 0.49. A light mouse has only about half the chance here.

## Count alleles

Each individual has **two** alleles of a gene. So 100 individuals have 200.

::: Step by step
? In 200 beetles there are 98 BB, 84 Bb, and 18 bb. What are the frequencies of B and b?
All alleles: 200 × 2 = 400
B: 98 × 2 + 84 = 280. 280 ÷ 400 = 0.70
b: 18 × 2 + 84 = 120. 120 ÷ 400 = 0.30
= p = 0.70 and q = 0.30. Together always 1.
:::

## What if nothing happens? Hardy and Weinberg

Suppose there is no selection, no mutation, no migration, random mating, and a very large population. Then the frequencies stay the same, generation after generation, and the genotypes are

**p² + 2pq + q² = 1** (BB, Bb, bb)

!draw 360 260 ; r 60 50 168 126 #a6d49a+K ; r 228 50 72 126 #d9e7a8+K ; r 60 176 168 54 #d9e7a8+K ; r 228 176 72 54 #f3d48a+K ; t 144 40 "B: 0.7" 15 ; t 264 40 "b: 0.3" 15 ; t 32 118 "B" 15 ; t 32 208 "b" 15 ; t 144 110 "BB" 17 ; t 144 132 "0.49" 16 ; t 264 110 "Bb" 17 ; t 264 132 "0.21" 16 ; t 144 200 "Bb" 17 ; t 144 220 "0.21" 16 ; t 264 200 "bb" 17 ; t 264 220 "0.09" 16 ; t 180 252 "0.49 + 0.42 + 0.09 = 1" 14 | A Punnett square for a whole population. The areas are the shares.

::: Compare with the beetles
? How many BB, Bb, and bb do you expect among 200 beetles? Does this fit the numbers above?
0.49 × 200 = 98. 0.42 × 200 = 84. 0.09 × 200 = 18
= Exactly. So this population shows no sign of selection on this gene.
:::

This equation is a **null model**: it tells what to expect if *nothing* is going on. If the real numbers are different, something is happening, and the search can begin.

::: From the recessive ones to the carriers
? 1 in 2,500 babies has a recessive disease. How many people are carriers?
q² = 1 ÷ 2,500 = 0.0004, so q = 0.02 and p = 0.98
2pq = 2 × 0.98 × 0.02 = 0.0392
= About 4%, or 1 in 25. Far more than one would think.
:::

## Selection moves the numbers

A model: bb beetles have only half the young of the others. Start with p = q = 0.5.

| Generation | q (allele b) | bb in percent |
| 0 | 0.50 | 25% |
| 1 | 0.43 | 18% |
| 2 | 0.37 | 14% |
| 5 | 0.26 | 7% |
| 20 | 0.09 | 1% |

::: Check the first step
? Of 100 beetles there are 25 BB, 50 Bb, 25 bb. Only half of the bb reproduce. What is q among the parents?
Parents count: 25 + 50 + 12.5 = 87.5, alleles 175
b: 50 + 2 × 12.5 = 75. 75 ÷ 175 ≈ 0.43
= 0.43, as in the table
:::

::: Why does it get slower?
? From generation 0 to 5, q falls by 0.24. From 5 to 20 only by 0.17. Why?
When b is rare, it is nearly always hidden in Bb, and those are not at a disadvantage.
= Selection does not "see" it. That is why harmful recessive alleles almost never disappear completely.
:::

## Three patterns of selection

!draw 360 200 ; - 14,130 110,130 K 2 ; - 132,130 228,130 K 2 ; - 250,130 346,130 K 2 ; c S 3 "M18 128Q40 126 50 70T82 128" ; c R 3.5 "M44 128Q66 126 76 60T108 128" ; > 50,46 76,46 R "" 3 ; c S 3 "M136 128Q160 126 180 84T224 128" ; c G 3.5 "M156 128Q172 126 180 40T204 128" ; c S 3 "M254 128Q278 126 298 62T342 128" ; c B 3.5 "M254 128Q266 124 274 72T297 118Q312 124 320 74T344 128" ; t 62 154 "directional" 14 R ; t 180 154 "stabilizing" 14 G ; t 298 154 "disruptive" 14 B ; t 62 174 "one end wins" 12 ; t 180 174 "the middle wins" 12 ; t 298 174 "both ends win" 12 ; t 180 194 "gray: before, color: after" 12 | Trait on the x-axis, number of individuals on the y-axis.

| Pattern | Average | Spread | Example |
| directional | shifts | about the same | beaks in a drought |
| stabilizing | stays | smaller | birth weight of babies |
| disruptive | may stay | larger, two peaks | African finches with either small or large beaks |

::: Which pattern?
? Lizards: before, average leg length 40 mm, range 30 to 50. After 20 generations, average 40 mm, range 36 to 44.
The average stays, the spread shrinks.
= Stabilizing
:::

## Chance plays a part, too

In small populations frequencies can change without any advantage. This is **genetic drift**. Toss a coin 10 times: 7 heads are nothing special. With 1,000 tosses, 700 heads would be unbelievable.

::: Drift or selection?
? On a tiny island with 12 birds the share of yellow ones rises from 25% to 50% in one year. In a population of 20,000 it rises from 25% to 50% over 30 years, a bit each year. Which case is good evidence for selection?
= The second one: large sample, steady trend. In the first one, three more yellow chicks are enough, and this can be chance.
:::

So statistics is needed for a good claim: sample size, repeated measurements, comparison with other places.

## Support an explanation

A good answer needs three numbers and one reason.

*Example:* The share of dark mice on the lava rose from 12% to 81% in 25 generations. When released, 45% of the dark but only 22% of the light mice survived. On light sand it was the other way around (18% and 41%). This shows that dark fur is an advantage on dark ground, because owls see dark mice less easily there. Since fur color is inherited, the share goes up.

::: What makes it strong?
? Which part of the text rules out that dark mice are simply healthier?
= The comparison on light sand. There the dark ones do worse.
:::

**Spreadsheet project:** Put p and the fitness values of BB, Bb, bb into cells and calculate the next p. Try: (1) a helpful *dominant* allele, (2) a helpful *recessive* one, both starting at 0.01. Which one takes off sooner? Why? *(The dominant one: it shows its effect in every carrier from the beginning.)*
