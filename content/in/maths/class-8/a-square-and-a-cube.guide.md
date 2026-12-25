## The lockers that stay open

A hundred lockers stand in a corridor, all shut. Person 1 opens every locker. Person 2 turns every second one, so 2, 4, 6 … are shut again. Person 3 turns every third one, and so on up to person 100. Which lockers are open at the end?

Look at locker 12. It is touched by persons 1, 2, 3, 4, 6 and 12: six times, so it ends up shut. Factors come in **pairs**: 1 with 12, 2 with 6, 3 with 4. Now locker 16: 1 with 16, 2 with 8, and 4 with itself. Five factors, an odd number, so it stays open.

Only a number that is some number times itself has such a lonely factor. The open lockers are 1, 4, 9, 16, 25, 36, 49, 64, 81 and 100. These are the **perfect squares**.

## A square grows by a corner

!draw 300 130 ; r 20 20 20 20 G 0 ; r 80 20 40 40 Y 0 ; r 80 20 20 20 G 0 ; r 160 20 60 60 L 0 ; r 160 20 40 40 Y 0 ; r 160 20 20 20 G 0 ; t 30 100 "1" 13 K ; t 100 100 "1 + 3" 13 K ; t 190 100 "1 + 3 + 5" 13 K | Every new border has two squares more than the one before

To go from n² to (n + 1)² you add a row of n, a column of n and one corner: 2n + 1. So 1 + 3 + 5 + … adds up to a square after every step. The first 20 odd numbers make 20² = 400, without any adding.

::: A square without multiplying
? You know that 35² = 1,225. What is 36²?
Add 35, 35 and 1
1,225 + 71
= 1,296
:::

It also works as a **test**. Take 1, 3, 5, 7 … away from a number. If you land exactly on 0, it was a square, and the number of steps is its root: 25 − 1 − 3 − 5 − 7 − 9 = 0, five steps, so √25 = 5.

## One glance at the end

| Last digit of n | Last digit of n² | Last digit of n³ |
| 0, 1, 5, 6 | the same | the same |
| 2 or 8 | 4 | 8 or 2 |
| 3 or 7 | 9 | 7 or 3 |
| 4 | 6 | 4 |
| 9 | 1 | 9 |

No square ends in 2, 3, 7 or 8. A square also never ends in a single zero: 10 × 10 brings two of them. But be careful with the other direction. 26 ends in 6 and is not a square. The last digit can only **rule out**.

Cubes may end in any digit, and each ending has just one root digit. That makes a fine trick.

::: Guess the cube root of 17,576
? Which number was cubed?
It ends in 6, so the root ends in 6
Without the last three digits it is 17
2³ = 8 and 3³ = 27, and 17 lies between them, so the tens digit is 2
= 26
:::

It works only if you know that the number is a perfect cube.

## Finding a root for certain

Break the number into primes. For a square root every prime needs a **partner**, for a cube root a **group of three**.

::: Is 1,372 a cube?
? If not, by what should you multiply it?
1,372 = 2 × 2 × 7 × 7 × 7
The 7s make a full group, the 2s lack one
Multiply by 2: 2,744
= 2,744 is 14 cubed
:::

If a number is no square, squeeze it. 250 lies between 15² = 225 and 16² = 256, much nearer to 256. So √250 is a little less than 16.

## The taxi that was not dull

The mathematician Hardy visited Srinivasa Ramanujan in hospital and said that his taxi had the dull number 1729. Ramanujan answered at once: it is the smallest number that is a sum of two cubes in two ways.

- 1³ + 12³ = 1 + 1,728 = 1,729
- 9³ + 10³ = 729 + 1,000 = 1,729

Ramanujan did not work this out in bed. He had written it down years earlier, because he liked to live with numbers.

Long before him, Aryabhata in 499 called both the figure and the number **varga**, and the cube **ghana**. The word *mula*, root of a plant, travelled through Arabic into Latin as *radix*. When you say “root”, you are translating an Indian word.

## Matchbox towers

Build cubes from matchboxes, sugar cubes or dice: 1, 8, 27. Now count the outside of the 27. How many of the small cubes have three faces to be painted, two, one, or none? (8, 12, 6 and 1.) Write the same four numbers for 4³ = 64. The corner number never changes. Which of the others grows fastest, and can you say why?
