## Two questions that sound alike

**A floor.** A room is 12 feet by 16 feet. It should be covered with square tiles, as large as possible and without cutting. How large?

**A garland.** You have marigold strings of 6 cm and jasmine strings of 8 cm. Two decorations should have the same length, one made of marigold only and one of jasmine only. How short can they be?

In the first one something is **cut up into equal parts**: the tile has to divide both 12 and 16. The answer is 4 feet, the highest common factor (HCF). In the second something is **repeated** until both meet: 24 cm is a multiple of 6 and of 8, the lowest common multiple (LCM).

| | HCF | LCM |
| Idea | the largest equal part | the first meeting |
| Words in a story | greatest, longest, equal groups | next time, smallest number, together again |
| Size | never above the smaller number | never below the larger number |

The last row is a quick check. If your HCF of 12 and 16 is 48, you have taken the wrong one.

## All factors out of the primes

Take a number apart until only primes are left. 90 = 2 × 3 × 3 × 5. Now every factor of 90 is made of some of these four bricks: 2 × 5 = 10, 3 × 3 = 9, 2 × 3 × 3 = 18. You will not miss any, and 4 cannot be one because there is only a single 2.

::: Rice in equal bags
? 84 kg of one rice and 108 kg of another are filled into bags of equal weight. How heavy can a bag be at most?
84 = 2 × 2 × 3 × 7
108 = 2 × 2 × 3 × 3 × 3
Bricks in both: 2, 2 and 3
= 12 kg
:::

Colour the common bricks. You see the HCF without any rule:

!strip 2:1 2:1 3:1 7:1 / 2:1 2:1 3:1 3:1 3:1 | 84 on top, 108 below. The first three bricks of both rows are the same: 2 × 2 × 3 = 12

For the LCM you need enough bricks to build **either** number. 84 wants two 2s, one 3 and a 7. 108 wants two 2s and three 3s. So take 2, 2, 3, 3, 3 and 7: the LCM is 756.

## Dividing both at once

With larger numbers it is faster to divide both by the same prime for as long as you can.

::: HCF and LCM of 72 and 120
? Take out common factors one after another.
Divide by 2: 36 and 60; by 2: 18 and 30; by 2: 9 and 15; by 3: 3 and 5
3 and 5 have nothing in common any more
HCF: 2 × 2 × 2 × 3 = 24
= 24, and the LCM is 24 × 3 × 5 = 360
:::

You need not stay with primes. If you see at once that both divide by 12, begin with 12.

## Patterns worth proving

Work out some pairs yourself before you read the right side.

| Two numbers | HCF | LCM |
| 7 and 28, one is a multiple of the other | the smaller one | the larger one |
| 14 and 15, neighbours | 1 | their product |
| 8 and 10, neighbouring even numbers | 2 | half their product |
| 9 and 16, co-prime | 1 | their product |

Why do neighbours have nothing in common? Suppose a number divides both 14 and 15. Then it also divides their difference, and that is 1. Only 1 divides 1. The same argument works for a million and one more.

And why is HCF × LCM equal to the product of the two numbers? Look at the bricks once more. The common ones go into the HCF, and *all* the others together with one set of the common ones go into the LCM. So every brick of both numbers is used exactly once. But beware: with **three** numbers this no longer works. For 2, 4 and 8 the HCF is 2 and the LCM 8, but the product is 64.

## The idli-vada game, faster

Count round the table. Say “idli” for multiples of 3, “vada” for multiples of 5 and “idli-vada” when both fit. The first time is at 15, the LCM. After that it happens at 30, 45, 60 … Every common multiple is a multiple of the LCM.

So how often up to 100? 100 ÷ 15 gives 6 and a rest: six times.

::: Together again
? One conch is blown every 45 minutes and one bell rings every 60 minutes. Both sound at 6 a.m.
45 = 3 × 3 × 5 and 60 = 2 × 2 × 3 × 5
LCM: 2 × 2 × 3 × 3 × 5 = 180 minutes
= At 9 a.m.
:::

## Tile your own room

Measure your room in centimetres and round to full tens. What is the largest square tile that fits without cutting? Often the HCF is tiny, for example 10 cm for 310 cm by 370 cm. How much would you have to change one wall so that tiles of 60 cm would fit? Now you know why builders think about tiles *before* they build.
