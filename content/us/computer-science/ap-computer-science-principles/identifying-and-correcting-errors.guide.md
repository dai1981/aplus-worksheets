## Two questions, four kinds of error

!tree Does_it_start?(Does_it_finish?(Is_it_right?(ok,logic),run-time),syntax) yn | Three questions lead you to the kind of error.

| It … | Kind |
| does not even start | **syntax** error |
| starts and then breaks off | **run-time** error |
| finishes, but the answer is wrong | **logic** error |
| the number is too large for the bits | **overflow** error |

::: Four snippets
? (a) `x ← (5 + 2` (b) `aList[0]` (c) `average ← a + b / 2` (d) a counter in 4 bits goes from 15 to 0
(a) A parenthesis is missing. (b) AP lists begin at 1; it happens only when the line is run. (c) It runs, but only b is halved. (d) 16 needs 5 bits.
= syntax, run-time, logic, overflow
:::

## The infinite loop: a logic error

```csp norun
points ← 1
REPEAT UNTIL (points = 14) {
  points ← points + 2
}
```

Trace it: 1, 3, 5, … 13, 15, 17 … All the values are odd. 14 never comes, and the loop never stops. Two repairs:

- `REPEAT UNTIL (points ≥ 14)` stops at 15.
- Start with 0 instead of 1: then 14 is really hit.

**Rule of thumb:** use ≥ or ≤ in loop conditions rather than =. It also works if the value is jumped over.

## Hand tracing: the most reliable tool in the exam

Make a table with a column for each variable, and a new row for each trip.

```csp
x ← 2
steps ← 0
REPEAT UNTIL (x ≥ 43) {
  x ← x * 2
  steps ← steps + 1
}
DISPLAY(steps)
---
5
```

| x | steps | x ≥ 43? |
| 2 | 0 | no |
| 4 | 1 | no |
| 8 | 2 | no |
| 16 | 3 | no |
| 32 | 4 | no |
| 64 | 5 | **yes**, stop |

Never do this "in your head." The wrong answers of the exam (4 and 6) are made exactly for people who do.

## Test cases that find something

A single test with a normal value finds very little. Choose for each condition:

1. a value **far below**
2. the value **just below** the border
3. the **border** itself
4. the value **just above**

::: Which test reveals it?
? Discount from 10 items on. The code says `IF (items > 10)`. Which one of the tests 3, 9, 10, 11, 50 shows the error?
3 and 9: no discount, correct. 11 and 50: discount, correct.
= Only 10. Four of the five tests would have said, "All is well."
:::

And do not forget the special cases: 0, a negative number, an empty list, two equal values, the last element.

## Extra DISPLAY statements

You do not see where it goes wrong? Make the invisible visible.

```csp
nums ← [4, 9, 2]
max ← 0
FOR EACH n IN nums {
  IF (n > max) {
    max ← n
  }
  DISPLAY(max)
}
---
4 9 9
```

It works. But with `[-4, -9, -2]` it shows 0 0 0, and 0 is not even in the list! The error is in line 2. **Repair:** `max ← nums[1]`.

::: Swapped lines
? The total should be displayed once at the end, but the program displays 5 12 14. What happened?
There are three numbers instead of one: DISPLAY ran three times.
= DISPLAY is inside the loop. Move it below the closing brace.
:::

## A strategy for "Which change fixes the program?"

1. Read what the program *should* do. Underline the exact words (*at least, first, each*).
2. Trace with a small input and find the first wrong value.
3. Now test each answer choice with the same input.
4. Two choices look good? Take a border value.

Do not choose the change that "looks nicer." Choose the one that makes the output right.

::: Repair it
? The procedure should tell whether *all* the numbers are positive.
```csp norun
FOR EACH n IN nums {
  IF (n > 0) {
    RETURN(true)
  }
}
```
With [5, −1] it already returns true at the 5.
= Turn it around: if n ≤ 0, RETURN(false). And only *after* the loop RETURN(true).
:::

## Not correct is not the same as inefficient

A slow program that gives right results has no error. A quick one with a wrong result does. And *correct for all my tests* does not mean *correct*: tests can show that errors are there, never that none are left.

**Train it:** take a short program that works, and build in one error of each kind. Swap with a classmate. Whoever names all of them and repairs them first wins.
