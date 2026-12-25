## Counting to 31 on one hand

Hold up your hand and give each finger a number: thumb **1**, pointing finger **2**, then **4**, **8** and **16**. A finger that is up counts. A finger that is down does not.

| Fingers up | Sum |
| thumb | 1 |
| thumb and pointing finger | 1 + 2 = 3 |
| middle finger alone | 4 (do not show this one to the teacher) |
| all five | 1 + 2 + 4 + 8 + 16 = 31 |

::: A new way to say your age
? Which fingers show 10?
= 8 and 2: ring finger and pointing finger. In binary, that is 01010
:::

## Why each place is double

In our normal numbers each place is worth **ten** times as much, because there are ten digits. In binary there are only two digits, so each place is worth **two** times as much.

!bits 10110 | 16 + 4 + 2 = 22

::: Read it
? What is 10011?
/ Write 16, 8, 4, 2, 1 above the digits.
= 16 + 2 + 1 = 19
:::

Do not add the digits themselves. In 10011 there are three ones, but the number is not 3.

## The other way: pay with cards

You have the cards 16, 8, 4, 2 and 1. You have to pay **exactly** 21. Always try the biggest one first.

::: Pay 21
? Does 16 fit? 8? 4? 2? 1?
= 16 fits, 5 is left. 8 is too big. 4 fits, 1 is left. 2 is too big. 1 fits
= Yes no yes no yes: **10101**
:::

There is only ever one way to pay. That is why every number has just one binary name.

## How many things can you say?

A lighthouse with one lamp can say two things: on or off. Two lamps can say four: 00, 01, 10, 11. Each new lamp **doubles** it.

| Bits | Patterns | Biggest number |
| 1 | 2 | 1 |
| 2 | 4 | 3 |
| 3 | 8 | 7 |
| 4 | 16 | 15 |
| 5 | 32 | 31 |

::: One less
? Why is the biggest number with 5 bits 31 and not 32?
= The first pattern, 00000, is used up for 0
? How many bits do you need for the 24 letters of a class code?
= Five. Four bits give only 16
:::

## From lamps to pictures

Take five bits per row, 1 for black. What is it?

!pixel 00100 01110 11111 01110 01010 | 4, 14, 31, 14, 10

Five numbers, and the picture can be sent by text. That is how a picture is stored: as numbers, and the numbers as bits.

## Is it odd?

Look only at the last digit. It is worth 1. All the others are even. So 1 at the end means odd, 0 means even. 110101 is odd, and you have not worked out anything.

## For families

Put five torches or mugs on the table: standing up for 1, upside down for 0. Show the date of a birthday. The question that helps most is "Which card do you try first?" Children who begin with the 1 instead of the biggest card soon get stuck.
