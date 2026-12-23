## Count to 31 on one hand

Hold up your right hand, palm towards you. The thumb is worth 1, the next finger 2, then 4, 8, 16. A finger that is **up** counts. A finger that is **down** is nought.

!bits 00101 | thumb and middle finger: 4 + 1 = 5

::: Show with your fingers
? a) 3 b) 6 c) 9 d) all five fingers up
= a) thumb + second b) second + middle c) thumb + ring finger d) 16 + 8 + 4 + 2 + 1 = 31
:::

With both hands you would get to 1,023!

## Why not ten?

We have ten fingers, so we have ten digits: 0 to 9. A computer has switches. A switch knows only two things: **off** and **on**. Telling *two* things apart is easy, even when there is dust or noise. Telling ten apart is not.

::: Lamp code
? Four lamps in a row: on, off, on, on. The places are worth 8, 4, 2, 1. Which number is that?
8 + 0 + 2 + 1 = 11
= 11
:::

## Every place is twice as much

In our numbers each place is worth **ten** times the one to its right. In binary it is **two** times.

| | | | | |
| **our numbers** | 1000 | 100 | 10 | 1 |
| **binary** | 8 | 4 | 2 | 1 |

::: Same digits, another number
? What is 101 a) in our numbers, b) in binary?
b) 4 + 1 = 5
= a) one hundred and one b) five
:::

## From our numbers to binary: pay with coins

You have one of each coin: 16, 8, 4, 2, 1. Pay **21**. Always take the biggest that still fits.

::: Pay 21
16 fits: 21 − 16 = 5 → 1
8 does not fit → 0
4 fits: 5 − 4 = 1 → 1
2 does not fit → 0
1 fits: 1 − 1 = 0 → 1
= 10101
:::

::: Your turn
? a) 13 b) 18 c) 30
13 = 8 + 4 + 1; 18 = 16 + 2; 30 = 16 + 8 + 4 + 2
= a) 1101 b) 10010 c) 11110
:::

## Things you notice

Write the numbers underneath one another, and look for patterns.

| | |
| 1 | 0001 |
| 2 | 0010 |
| 3 | 0011 |
| 4 | 0100 |
| 5 | 0101 |
| 6 | 0110 |
| 7 | 0111 |
| 8 | 1000 |

::: Detective questions
? a) What do all odd numbers have at the end? b) What happens to the digits from 3 to 6? c) What comes after 1111?
= a) a 1 b) The number doubles: every digit moves one place to the left, and a 0 comes in. c) 10000. It is like the change from 999 to 1000
:::

## How many can you write?

With 1 bit: 2 numbers (0 and 1). With each further bit it is twice as many.

::: Double it
2 → 4 → 8 → 16 → 32 → 64 → 128 → 256
? How many different numbers can 8 bits show? And which is the biggest?
= 256 different ones, from 0 to **255**. The nought counts too!
:::

Eight bits are called a **byte**. If you have ever seen a 255 in a drawing program, now you know where it comes from.

## Pictures out of noughts and ones

!pixel 01100110 11111111 11111111 01111110 00111100 00011000 | 1 = dark, 0 = white

::: Draw a row
? The third row was 11111111. What would you see if it were 11100111?
= A gap of two squares in the middle of the heart
:::

Make a picture of your own, 8 squares wide. Read the rows out over the phone to a friend. If she draws the same, you have sent a picture with nothing but 0 and 1. It is exactly what your camera does.

::: A birthday card
? On the cake there are five candles in a row: lit, out, out, out, lit. How old is the child?
16 + 1 = 17
= 17
:::
