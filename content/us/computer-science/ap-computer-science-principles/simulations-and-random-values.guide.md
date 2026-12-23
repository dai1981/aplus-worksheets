## RANDOM(a, b): both ends belong to it

RANDOM(1, 6) can give 1, 2, 3, 4, 5, or 6. **Number of possibilities: b − a + 1.**

::: Count and calculate
? RANDOM(10, 25): how many values? How likely is a 10?
25 − 10 + 1
= 16 values, each with {1/16}
:::

## What can never appear?

::: Multiplied by 5
? DISPLAY(RANDOM(2, 12) * 5). Which cannot appear: 10, 22, 35, 60?
Smallest 10, largest 60, only multiples of 5
= 22
:::

::: Two traps in one
? RANDOM(1, 3) + RANDOM(1, 3) and `2 * RANDOM(1, 3)`. Which values are possible in each case?
First: 2, 3, 4, 5, 6. Second: 2, 4, 6.
= In the first case two *different* random numbers are drawn, in the second just one, doubled.
:::

## Probability from code

::: Turn the condition into a number
? IF (RANDOM(1, 20) ≤ 19) → "rain," otherwise "sun"
Of 20 values, 19 fulfill it.
= 95% rain, 5% sun
:::

And backward: *"In 30% of the cases …"*

| Wanted | Condition |
| 30% | `RANDOM(1, 10) ≤ 3` |
| 25% | `RANDOM(1, 4) = 1` |
| 1 out of 1,000 | `RANDOM(1, 1000) = 1` |

::: Two random numbers in an ELSE
? 50% red, 30% blue, 20% green. A student writes: IF (RANDOM(1,10) ≤ 5) red, ELSE IF (RANDOM(1,10) ≤ 8) blue, ELSE green. What is wrong?
The second question draws a *new* number: 80% of the remaining 50% become blue, that is 40%.
= Draw once and store it: r ← RANDOM(1, 10). Then ask twice about the same r.
:::

```csp norun
r ← RANDOM(1, 10)
IF (r ≤ 5) {
  DISPLAY("red")
}
ELSE {
  IF (r ≤ 8) {
    DISPLAY("blue")
  }
  ELSE {
    DISPLAY("green")
  }
}
```

A random element from a list: `aList[RANDOM(1, LENGTH(aList))]`

## What is a simulation?

A simulation imitates something real and leaves out what is unimportant for the question. So it is an **abstraction**.

A traffic simulation needs positions and speeds of the cars. It does *not* need the color. (Unless you want to find out whether red cars are seen better!) *Which details may be left out depends on the question.*

| Good because … | But … |
| no danger (earthquake, crash) | what is left out may be important |
| cheaper than reality | the model contains the opinions of its makers |
| slow things fast, quick things slow | results are predictions, not facts |
| can be repeated with changed values | needs data and computing time |

::: Simulate or measure?
? (a) How far is it from the classroom to the gym? (b) What will happen to the sea level by 2100? (c) How well does a bridge hold in a storm?
= (a) just measure it. (b) and (c) simulate: one cannot be waited for, the other is dangerous and expensive.
:::

## A complete one: how long is the line?

```csp norun
waiting ← 0
longest ← 0
REPEAT 480 TIMES {
  waiting ← waiting + RANDOM(0, 2)
  IF (waiting > 0) {
    waiting ← waiting - 1
  }
  IF (waiting > longest) {
    longest ← waiting
  }
}
DISPLAY(longest)
```

Each trip is one minute: 0, 1, or 2 customers arrive, and one is served. 480 minutes are 8 hours.

::: What has been simplified?
? Name three things. And how could you improve it?
= Everybody takes exactly one minute; nobody goes away because of the long line; lunch hour is just like the morning. Better: more customers around noon, for example with RANDOM(0, 3).
:::

*And which question does the shop owner really have?* "Do I need a second register?" For that, let two customers be served per minute (without going below 0), and compare the longest lines.

## Once is never

With random numbers each run gives a different result. One single run says nearly nothing. Therefore: run it a thousand times, and look at the average and the spread.

```py
import random
random.seed(1)
for n in [10, 100, 10000]:
    six = 0
    for i in range(n):
        if random.randint(1, 6) == 6:
            six += 1
    print(n, round(six / n, 3))
```

With few throws the share is far away from 0.167, with many it comes closer. It does *not* mean that after ten throws without a 6 one is "due." The dice have no memory.

**A bet against your friends:** in a group of 23 people the chance that two have their birthday on the same day is over 50%. Nobody believes it. Write the simulation: draw 23 numbers from 1 to 365, look for two equal ones, repeat 10,000 times. Then collect your winnings.
