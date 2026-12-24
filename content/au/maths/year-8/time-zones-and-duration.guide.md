## Count on, don't subtract

An hour has 60 minutes. That's why written subtraction, with its tens and hundreds, goes wrong. Count forwards along a line instead.

::: Three hops
? How long is it from 10:35 am to 4:20 pm?
10:35 → 11:00 is 25 min
11:00 → 4:00 pm is 5 h
4:00 → 4:20 is 20 min
= 5 h 45 min
:::

::: Past midnight
? A night train leaves at 21:48 and arrives at 06:15.
21:48 → 22:00: 12 min
22:00 → 00:00: 2 h
00:00 → 06:15: 6 h 15 min
= 8 h 27 min
:::

And when you type a time into a calculator: 2 h 45 min is 2.75 hours, not 2.45. Divide the minutes by 60.

## The 24-hour clock

From 1 pm on, add 12. There are only two awkward moments:

| 12-hour | 24-hour |
| 12:20 am (just after midnight) | 00:20 |
| 9:05 am | 09:05 |
| 12:20 pm (just after noon) | 12:20 |
| 9:05 pm | 21:05 |

## Why there are time zones at all

The Earth turns once, 360°, in 24 hours. That makes 15° in an hour. When the sun's at its highest in Sydney, it's still morning in Perth. If every town went by its own sun, no timetable would work, so whole regions agree on one time.

UTC is the world's reference time. UTC+10 means "ten hours ahead of it".

!draw 430 110 ; r 10 40 100 60 L+G ; r 110 40 100 60 H+G ; r 210 40 100 60 G ; r 310 40 110 60 H+G ; t 60 66 "Perth" 15 G ; t 60 88 "+8" 15 G ; t 160 66 "Darwin" 15 G ; t 160 88 "+9:30" 15 G ; t 260 66 "Brisbane" 15 W ; t 260 88 "+10" 15 W ; t 365 66 "Auckland" 15 G ; t 365 88 "+12" 15 G ; t 75 28 "west: earlier" 15 G ; t 355 28 "east: later" 15 G | Standard time, from west to east. Adelaide has the same standard time as Darwin; Sydney, Melbourne, Canberra and Hobart the same as Brisbane.

**The sun rises in the east. So the east is ahead.** Going east, add. Going west, subtract.

## Winter and summer in Australia

In winter there are three zones. From the first Sunday in October to the first Sunday in April, some states put their clocks forward by an hour, and then there are *five* different times.

| In January | UTC |
| Western Australia | +8 |
| Northern Territory | +9:30 |
| Queensland | +10 |
| South Australia | +10:30 |
| NSW, Victoria, Tasmania, ACT | +11 |

So in January, Brisbane is half an hour *behind* Adelaide although it's much further east. Odd, but true.

::: Winter
? It's 6:15 pm in Hobart in July. What time is it in Adelaide and in Perth?
Adelaide: half an hour less
Perth: 2 hours less
= 5:45 pm and 4:15 pm
:::

::: Summer
? A cricket match starts in Perth at 1:10 pm in January. When do you have to switch on the TV in Melbourne?
+8 and +11: a difference of 3 hours, and Melbourne is ahead
= 4:10 pm
:::

There are some lovely exceptions. Broken Hill lies in New South Wales but keeps South Australian time. On Lord Howe Island, the clocks move by only half an hour.

## Around the world

Find the difference between the two UTC numbers first. If one's positive and the other negative, the difference is the *sum*.

::: Calling Seattle
? In January, Seattle is UTC−8 and Sydney is UTC+11. It's 10 am on Saturday in Sydney. What time is it in Seattle?
Difference: 11 − (−8) = 19 hours
Go back 24 hours, then forward 5: Friday 10 am, 3 pm
= Friday, 3 pm
:::

Going back 24 and correcting is often easier than going back 19.

Always give the **day** as well. When Australians wake up, half of the world is still in yesterday.

## Flights: two steps

Never add the flying time and the time difference in one go. First stay in the time zone you started from. Then change the clock.

::: Sydney to Los Angeles
? A flight leaves Sydney (UTC+10) at 11:20 am on a Tuesday in July and takes 13 h 30 min. Los Angeles is UTC−7. When does it land, local time?
11:20 am + 13 h 30 min = 12:50 am on Wednesday, Sydney time
Difference: 17 hours, and Los Angeles is behind
12:50 am Wednesday − 17 h
= 7:50 am on Tuesday
:::

You land three and a half hours *before* you took off! It isn't magic. You've crossed the International Date Line. On the way home you'll lose a day instead.

::: How long was the flight?
? A plane leaves Perth (UTC+8) at 23:55 and arrives in Melbourne (UTC+10, June) at 05:20. How long did it take?
Turn the arrival into Perth time: 03:20
23:55 → 03:20
= 3 h 25 min
:::

## A meeting for four

You want to video call three cousins, in Perth, in Singapore (UTC+8) and in London (in July, UTC+1). You live in Brisbane. Everybody's awake from 7 am to 10 pm. Draw four strips of 24 hours, one below the other, and shift each by its difference. Which hours work for all of you? How does it change in January, when London is UTC+0?

## For parents and carers

Do you know anyone overseas or in another state? Ask your child, "Can we ring them now?" and let them work it out, including the day. And before a trip, look at the ticket together: departure and arrival are both in local time. How long is the flight *really*?
