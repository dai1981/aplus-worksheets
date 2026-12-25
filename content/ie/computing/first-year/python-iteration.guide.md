## Ten lengths of the pool

A swimming coach does not shout “swim a length” ten separate times. She says “ten lengths” once. A loop is the same bargain: you write the work once and say how often it is to be done.

```py
for length in range(1, 11):
  print("Length", length)
```

This prints ten lines, from Length 1 to Length 10. The number 11 never appears. **range(a, b) stops just before b**, and the quickest way to know how many rounds you get is to take the numbers away: 11 − 1 = 10.

| You write | i takes the values | Rounds |
| `range(5)` | 0, 1, 2, 3, 4 | 5 |
| `range(1, 6)` | 1, 2, 3, 4, 5 | 5 |
| `range(4, 16, 3)` | 4, 7, 10, 13 | 4 |
| `range(6, 0, -1)` | 6, 5, 4, 3, 2, 1 | 6 |

The third number is the step. With a step, count on from the start and stop as soon as the next jump would reach or pass the end.

## for or while?

Ask one question: **do I know the number of rounds before I start?**

If you do, use `for`. If you are waiting for something to happen, use `while`. A coach who says “swim until you are tired” cannot write down a number.

```py
savings = 40
weeks = 0
while savings < 100:
  savings = savings + 15
  weeks = weeks + 1
print(weeks, savings)
---
4 100
```

Two things in that loop are easy to miss. The condition is tested **before** each round, never in the middle. And something inside the loop must change it: without `savings = savings + 15` the program would run until the battery dies. That is an infinite loop, and Ctrl + C (or the stop button) ends it.

## Follow the program with a pencil

When the output surprises you, do not stare at the screen. Draw a table with one row for each round.

```py
total = 0
for i in range(2, 6):
  total = total + i
print(total)
---
14
```

| Round | i | total after the line |
| 1 | 2 | 2 |
| 2 | 3 | 5 |
| 3 | 4 | 9 |
| 4 | 5 | 14 |

`total` is called an **accumulator**. It has to be set to 0 *above* the loop. Put that line inside, and it goes back to 0 in every round.

## A loop inside a loop

The inner loop runs from start to finish for *every* round of the outer one. Think of a clock: the minute hand goes all the way round before the hour hand has moved by one number.

```py
for row in range(3):
  for seat in range(4):
    print("*", end=" ")
  print()
---
* * * *
* * * *
* * * *
```

Three rows of four stars: the inner line ran 3 × 4 = 12 times. For the number of rounds you multiply. You do not add.

## Where marks are lost

- **One too few.** To print 1 to 20 you need `range(1, 21)`.
- **The last value.** After `for i in range(4, 16, 2)` the last i is 14, not 16.
- **Too far in, or not far enough.** Everything that is indented belongs to the loop. A `print` that should come once at the end goes back to the left margin.
- **while with = instead of ==.** `while x = 5:` does not even start. One = stores, two == compare.

## For your own project

In the Junior Cycle short course in Coding you use loops in Strand 1, and again when you build your final project. Try this version of a guessing game. The number of guesses is not known in advance, so it needs `while`:

```py
# input: 8
# input: 3
# input: 7
secret = 7
guess = int(input("Guess: "))
while guess != secret:
  print("Not yet")
  guess = int(input("Guess: "))
print("Got it!")
```

Then change it: count the guesses, and after a wrong one print *too high* or *too low*.

## Check yourself

1. How many times does `for n in range(3, 12):` go round?
2. What is the last value of i in `range(10, 40, 10)`?
3. x starts at 2 and is doubled while x < 30. What is x at the end?

*Answers: 1. 9 times. 2. 30. 3. 32, because 2, 4, 8, 16 are still below 30 and get doubled once more.*
