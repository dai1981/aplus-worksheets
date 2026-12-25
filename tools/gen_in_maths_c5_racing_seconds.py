# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 12: Racing Seconds. Seconds, minutes and hours, races, short durations (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "racing-seconds", 12, "M", 12, "Racing Seconds", "Time: Seconds, Minutes and Hours", "time",
     "Time: feeling and measuring seconds, converting between seconds, minutes and hours, finding how long something takes, and comparing times in races (summary of NCERT Maths Mela Class 5)",
     "Class 5 Racing Seconds worksheet (Maths Mela Chapter 12): seconds, minutes and hours, race times and how long things take. 100 questions with answers.",
     "60 seconds = 1 minute, 60 minutes = 1 hour.", "In a race, less time means faster.",
     "<ul><li>1 minute = 60 seconds, 1 hour = 60 minutes. Time does not go in tens or hundreds.</li><li>135 seconds: take out 60 as often as you can. That is 2 minutes 15 seconds.</li><li>Adding times: when the seconds reach 60, they make a new minute.</li></ul>",
     [('Write 3 minutes 20 seconds in seconds.', ['3 × 60 = 180', '180 + 20'], '200 seconds'), ('Asha needs 95 seconds, Omar 1 minute 28 seconds. Who is faster?', ['1 minute 28 seconds = 88 seconds', '88 is less than 95'], 'Omar, by 7 seconds')],
     [['Writing 3 minutes 20 seconds as 320 seconds', 'A minute has 60 seconds, so it is 200.'], ['Thinking the greater time wins', 'The fastest runner has the smallest time.'], ['Writing 50 s + 30 s as 80 seconds and stopping there', '80 seconds is 1 minute 20 seconds.']],
     [('How can a child count seconds without a watch?', 'Say “one thousand one, one thousand two …” calmly. Each one takes about a second.'), ('How long is the national anthem?', 'The full version of Jana Gana Mana takes about 52 seconds.'), ('How many seconds are in an hour?', '60 × 60 = 3,600.')],
     [('How long is a second?', [co(O.feel, 20)]),
      ('Seconds, minutes, hours', [co(O.conv_s, 20)]),
      ('At the races', [co(O.race, 20)]),
      ('Start, end, how long', [co(O.clk, 20)]),
      ('Mixed bag', [co(O.conv_s, 6), co(O.race, 7), co(O.clk, 7)])], 60512)
