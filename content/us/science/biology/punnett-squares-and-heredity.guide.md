## A monk, some peas, and a ratio

Between 1856 and 1863 Gregor Mendel grew about 28,000 pea plants in a monastery garden. Others had crossed plants before him. Mendel did something new: he **counted**. When he crossed purple with white, all young plants were purple. When he crossed *those* with each other, he got 705 purple and 224 white ones.

::: What did Mendel see?
? What is the ratio of 705 to 224?
705 ÷ 224 ≈ 3.15
= About 3 : 1. This number was the key to genetics.
:::

## Vocabulary in one table

| Word | Meaning | Example |
| allele | version of a gene | P (purple), p (white) |
| genotype | the two alleles | PP, Pp, pp |
| phenotype | what you can see | purple, white |
| homozygous | two equal alleles | PP, pp |
| heterozygous | two different ones | Pp |
| carrier | has a recessive allele without showing it | Pp |

## Every cross in four steps

1. Write down the genotypes of the parents.
2. Write the alleles of one parent on top, those of the other at the side.
3. Fill in the boxes.
4. Count: first genotypes, then phenotypes.

| Cross | Genotypes | Phenotypes |
| PP × pp | all Pp | all dominant |
| Pp × Pp | 1 PP : 2 Pp : 1 pp | 3 : 1 |
| Pp × pp | 1 Pp : 1 pp | 1 : 1 |
| PP × Pp | 1 PP : 1 Pp | all dominant |

Learn these four and you can recognize parents from the ratio of the children.

::: Backward
? 52 of 101 puppies have long hair (recessive), the rest short hair. What were the parents?
About 1 : 1
= Ss × ss
:::

**Test cross:** Is this purple plant PP or Pp? Cross it with pp. If a single white plant appears, it is Pp. If you see 10 purple ones and no white one, then PP is very likely. (With Pp, the chance of this would be ({1/2})^10, less than 0.1%.)

## It is all probability

One box in a Punnett square means a **chance** of {1/4} for *each* child. Nature has no memory.

::: The third child
? Two carriers of a recessive disease have two children, both ill. What is the risk for the third?
The first two do not change anything.
= {1/4}, or 25%, as before
:::

::: Several children: multiply
? Two carriers (Cc × Cc) plan three children. What is the probability that all three are healthy?
{3/4} × {3/4} × {3/4} = {27/64} ≈ 0.42
= About 42%
:::

::: At least one
? What is the probability that at least one of the three is ill?
1 − 0.42 = 0.58
= About 58%
:::

**Small samples jump, large ones calm down.**

| Offspring | Expected recessive (25%) | Found | In percent |
| 8 | 2 | 4 | 50% |
| 80 | 20 | 23 | 29% |
| 800 | 200 | 206 | 26% |

So a family with 4 children does not contradict 3 : 1 when two of them show the recessive trait. For Mendel's law you need hundreds.

## Two genes at a time

Genes on different chromosomes are inherited **independently**. So you can multiply the chances. For AaBb × AaBb:

| Phenotype | Calculation | Of 16 |
| A and B | {3/4} × {3/4} | 9 |
| A, not B | {3/4} × {1/4} | 3 |
| B, not A | {1/4} × {3/4} | 3 |
| neither | {1/4} × {1/4} | 1 |

That is the famous **9 : 3 : 3 : 1**, without drawing 16 boxes.

::: Use the shortcut
? AaBb × aabb. What share of the offspring is aabb?
Aa × aa gives {1/2} aa. Bb × bb gives {1/2} bb. {1/2} × {1/2} = {1/4}
= 25%
:::

## When it is not that simple

| Pattern | What you see | Example |
| incomplete dominance | Rr looks *in between* | red × white snapdragon = pink |
| codominance | *both* are visible | blood type AB |
| multiple alleles | more than two versions exist | A, B, O |
| polygenic | many genes add up | height, skin color |
| X-linked | the gene lies on the X | color blindness |

::: Blood types
? The mother has type A (AO), the father type B (BO). Which types are possible in the children?
AB, AO, BO, OO
= AB, A, B, and O, each with 25%
:::

**X-linked:** Males have only one X. So one recessive allele is enough.

!draw 360 240 ; t 200 20 "father X Y" 14 ; t 164 48 "X" 18 B ; t 256 48 "Y" 18 B ; t 40 96 "mother" 13 ; t 40 112 "(carrier)" 13 ; t 96 100 "X" 18 R ; t 96 176 "Xc" 18 R ; r 118 58 92 74 #dfeffb+K ; r 210 58 92 74 #dfeffb+K ; r 118 132 92 74 #dfeffb+K ; r 210 132 92 74 #e2b7b2+K ; t 164 90 "X X" 17 ; t 164 114 "daughter" 12 ; t 256 90 "X Y" 17 ; t 256 114 "son" 12 ; t 164 164 "X Xc" 17 ; t 164 188 "carrier" 12 ; t 256 164 "Xc Y" 17 ; t 256 188 "color-blind" 12 ; t 200 230 "c = allele for color blindness" 13 | Half of the sons are color-blind, none of the daughters.

::: From the father
? A color-blind father and a mother without the allele have a son. Can he be color-blind through his father?
A son gets the Y from his father.
= No. But all daughters are carriers.
:::

## Variation in a whole population

If a trait depends on several genes and on the environment, you do not get two or three groups but a bell-shaped distribution.

!graph 5 25 <150:2 150-160:9 160-170:21 170-180:20 180-190:8 >190:2 | Heights in cm of 62 students.

::: Explain the shape
? Why are the middle values the most common ones?
There are many ways to combine "tall" and "short" alleles half and half, but only one way to have all "tall".
= The same reason why with 10 coins you get 5 heads much more often than 10
:::

## Read a family tree

In a **pedigree** squares are males, circles females, filled symbols show the trait. Two rules help:

- Two parents **without** the trait have a child with it → the trait is recessive, and both are carriers.
- Two parents **with** the trait have a child without it → the trait is dominant.

Common mistake: "Dominant traits are the most common ones." Having six fingers is dominant, and very rare.

**Coin lab:** Two coins, heads = B, tails = b. Toss both 40 times and write down BB, Bb, bb. Combine the results of the whole class. Compare the percentages of one group with those of all. Which come closer to 25 : 50 : 25, and why?
