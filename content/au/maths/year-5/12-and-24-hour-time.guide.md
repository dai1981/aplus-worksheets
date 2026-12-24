## Why have two systems?

"Meet me at 8." In the morning or in the evening? With friends you can guess. With a plane you can't. If you get it wrong, you've missed it by 12 hours.

So airports, trains, hospitals and the army count the hours of the day from 0 to 23. Every minute of the day has its own name, and nobody needs am or pm.

!line 0 24 1 0 12 24 | One whole day. Midnight, midday, and midnight again.

## Afternoon: add 12

After midday, 12-hour time starts again at 1. 24-hour time just keeps counting: 13, 14, 15…

| 12-hour | 24-hour |
| 1:00 pm | 13:00 |
| 3:45 pm | 15:45 |
| 6:30 pm | 18:30 |
| 11:59 pm | 23:59 |

The minutes never change. Only the hour does.

A quick way to go back: subtract 12. Or subtract 2 and look at the last digit. 17 − 2 = 1**5**, so 5 pm. 21 − 2 = 1**9**, so 9 pm. (For 20 and 22, the answers are 8 and 10. You'll know those by heart soon.)

## Morning: four digits, please

7:05 am is **07:05**. Put a zero in front so there are always four digits. It isn't there to change the time. It is there so that nobody thinks a digit has gone missing.

## The two hours that break the rule

Everybody trips over 12.

- 12:20 **pm** is just after midday. It is **12:20**. Don't add 12. There is no 24:20!
- 12:20 **am** is just after midnight. The day is twenty minutes old and *no* hours have passed: **00:20**.

::: Late night
? A movie finishes at 12:15 am. Write that in 24-hour time.
It is after midnight, so the hour is 00.
= 00:15
:::

::: Which came first?
? On the same day: 12:40 am, 09:15, 12:05 pm, 21:00
In 24-hour time: 00:40, 09:15, 12:05, 21:00
= They are already in order. 12:40 am is the earliest.
:::

That's another good thing about 24-hour time. To sort the times, sort the numbers.

## From a clock face

A clock face can't tell you which half of the day it is. You need a clue.

!clock 6:40 | 20 to 7. Breakfast or dinner?

::: Read the clue
? Mia is watching the sunset. The clock shows 20 to 7. Write the time in 24-hour time.
20 to 7 is 6:40. Sunset is in the evening, so pm.
6 + 12 = 18
= 18:40
:::

## How long is the trip?

You can't subtract as if they were ordinary numbers. 16:10 − 14:35 on a calculator gives 175. That is nonsense, because an hour has 60 minutes and not 100.

Jump instead.

!jumps 14:35 25_min 15:00 1_h 16:00 10_min 16:10 | 25 min + 1 h + 10 min = 1 hour 35 minutes

::: Past midnight
? A flight leaves at 22:50 and lands at 01:15 the next day. How long is it?
22:50 to 23:00 is 10 minutes.
23:00 to 01:00 is 2 hours.
01:00 to 01:15 is 15 minutes.
= 2 hours 25 minutes
:::

::: When does it arrive?
? A bus leaves at 09:48 and takes 2 hours 15 minutes. When does it arrive?
09:48 and 2 hours is 11:48.
12 minutes more is 12:00. 15 − 12 = 3 left.
= 12:03
:::

Add the hours first, then the minutes. If the minutes come to 60 or more, change 60 of them into an hour.

## Reading a timetable

| Station | Train A | Train B | Train C |
| Redfield | 16:52 | 17:14 | 17:36 |
| Hillview | 17:05 | – | 17:49 |
| Parkside | 17:21 | 17:38 | 18:05 |

Go **down** a column to follow one train. Go **across** a row to see when trains stop at one place. The dash means that Train B does not stop there.

::: Don't be late
? You must be in Parkside by quarter to 6. What is the latest train you can take from Redfield?
Quarter to 6 in the evening is 17:45.
Train C arrives at 18:05: too late. Train B arrives at 17:38.
= Train B, at 17:14
:::

::: Which is quicker?
? How long do Train A and Train B take from Redfield to Parkside?
A: 16:52 to 17:21 is 8 + 21 = 29 minutes.
B: 17:14 to 17:38 is 24 minutes.
= Train B is 5 minutes quicker
:::

## One more thing: places

At 18:00 in Sydney it is not 18:00 in Perth. Perth is 2 hours behind, and 3 hours behind in summer when Sydney changes its clocks and Perth does not. So a flight timetable always uses the **local** time of each city. You will work with time zones later on.

## Live in 24-hour time

Change your watch, tablet or phone to 24-hour time for a week. At first you will do the sum. By Friday you will *see* 19:30 and think "dinner".

Then write your own timetable for Saturday, from 07:00 to 21:00, and work out how much of the day goes on sport, screens, meals and sleep. Do the times add up to 24 hours?

## For parents and carers

Plan a real trip together with a real timetable. "We have to be at the airport by 13:20. The bus takes 45 minutes. When do we leave the house?" Working backwards from a deadline is the hardest kind of time problem, and it's the one adults use the most.
