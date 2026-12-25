## What a queue can tell you

Seven children stand in a queue. Each one calls out how many children **in front** are taller than he or she is. From front to back you hear 0, 0, 2, 1, 0, …

You see nobody, and yet you know a lot. The child at the very front always says 0, because nobody stands before him. The third child can say 2 at most. And somebody who says 0 further back? He or she is taller than everyone in front.

::: Is this possible?
? Five children call out 0, 1, 2, 3, 4.
The second says 1, so the first is taller than the second
The third says 2, so both in front are taller, and so on
= Yes: they stand from the tallest at the front to the shortest at the back
:::

Try it at home with bottles instead of children. When do all of them say 0?

## Odd or even is enough

You have five cards. Every card shows an odd number, and they should add up to 30. Search as long as you like, you will not find them. The reason is **parity**: whether a number is odd or even.

An even number falls into pairs. An odd one leaves a single dot over.

!pairs 7 5 | Two odd numbers together: the two single dots find each other, and the sum is even

So single dots cancel in twos. Five odd numbers leave one single dot, and 30 has none. That is why it cannot work.

| | Example | Result |
| even + even | 18 + 44 | even |
| odd + odd | 85 + 63 | even |
| odd + even | 91 + 18 | odd |
| odd × odd | 13 × 27 | odd |
| even × anything | 8 × 15 | even |

For a long sum, don’t add at all. **Count the odd numbers.** 43 + 37 + 28 + 51 has three of them, so the sum is odd.

With letter-numbers you write this for all cases at once. 2n is even whatever n may be, and 2n − 1 gives the nth odd number. The 100th odd number is 2 × 100 − 1 = 199.

## A square with nine rooms

Put the numbers 1 to 9 into nine rooms so that every row, every column and both diagonals have the same sum. Do not guess wildly. Think first.

!draw 200 172 ; r 30 8 46 46 F ; r 76 8 46 46 F ; r 122 8 46 46 F ; r 30 54 46 46 F ; r 76 54 46 46 Y ; r 122 54 46 46 F ; r 30 100 46 46 F ; r 76 100 46 46 F ; r 122 100 46 46 F ; t 53 37 "2" 18 ; t 99 37 "7" 18 ; t 145 37 "6" 18 ; t 53 83 "9" 18 ; t 99 83 "5" 18 ; t 145 83 "1" 18 ; t 53 129 "4" 18 ; t 99 129 "3" 18 ; t 145 129 "8" 18 | One solution. All others come from it by turning or mirroring

::: Why must 5 stand in the middle?
? All nine numbers add up to 45. Three rows are equal, so each has the sum 15.
Four lines pass through the middle; together they make 4 × 15 = 60
They cover every room once, and the middle three times more
60 = 45 + 3 × middle
= The middle is 15 ÷ 3 = 5
:::

And the 1? With 1 you need 14 more: 5 + 9 or 6 + 8. That is only two lines. A corner has three lines, so 1 has to be in the middle of an edge.

In Khajuraho, a 4 by 4 square is carved into the Parshvanatha temple. It is about a thousand years old and is called the **Chautisa Yantra**, because each row makes 34:

- 7, 12, 1, 14
- 2, 13, 8, 11
- 16, 3, 10, 5
- 9, 6, 15, 4

Check the columns and the diagonals. Then look at the four numbers in each corner block. There is more in it than you expect.

## Rhythms and their numbers

In poetry a short syllable takes one beat and a long one takes two. In how many ways can you fill 4 beats?

- short short short short
- short short long, short long short, long short short
- long long

That makes 5. For 5 beats, a rhythm ends either with a short syllable (then 4 beats come before it) or with a long one (then 3 come before it). So there are 5 + 3 = 8. This gives **1, 2, 3, 5, 8, 13, 21, 34 …**, each number being the sum of the two before it.

Around the year 700, **Virahanka** wrote this down for poets. Gopala and Hemachandra followed. In Europe the numbers became known in 1202 through Fibonacci, and many books still carry only his name. Count the petals of a daisy: often there are 13, 21 or 34.

Their parity has a rhythm too: odd, even, odd, odd, even, odd, odd, even.

## Digits in disguise

Each letter stands for one digit, and different letters for different digits.

::: T + T + T = UT
? Which digit is T?
Three times T has to end in T itself; that fits only 0 and 5
0 + 0 + 0 would not have two digits
5 + 5 + 5 = 15
= T is 5 and U is 1
:::

::: K2 + K2 = HMM
? Begin at the units: 2 + 2
So M is 4. Two numbers below 100 stay below 200, so H is 1
Twice K2 is 144
= K is 7 and H is 1: 72 + 72 = 144
:::

Always begin where the fewest digits are possible. Usually that is the ones place, or a letter at the very front that can only be 1.

## Invent one for the breakfast table

Take a true sum with two-digit numbers, such as 27 + 27 = 54. Replace equal digits by equal letters. Before you pass it on, check whether there is **only one** answer. If there are several, reveal one digit.
