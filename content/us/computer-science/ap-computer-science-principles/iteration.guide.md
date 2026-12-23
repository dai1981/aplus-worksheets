## UNTIL means: stop when true

In Python you say *while* (keep going as long as). In the exam language you say **REPEAT UNTIL** (stop as soon as). The conditions are opposites!

| Python | AP |
| `while x < 100` | `REPEAT UNTIL (x ≥ 100)` |
| `while x != 0` | `REPEAT UNTIL (x = 0)` |

And the condition is checked **before** each trip. If it is true right at the start, the block does not run at all.

::: Zero times
? n ← 50. In REPEAT UNTIL (n > 20) it says n ← n + 1. What is n?
50 > 20 is already true.
= 50
:::

## Tracing: three columns

```csp
x ← 2
REPEAT UNTIL (x ≥ 100) {
  DISPLAY(x)
  x ← x * 2
}
---
2 4 8 16 32 64
```

| x at the check | ≥ 100? | displayed |
| 2 | no | 2 |
| 4 | no | 4 |
| … | | |
| 64 | no | 64 |
| 128 | yes | nothing |

Six numbers. And what is x afterward? **128**, not 64. *"What is displayed last"* and *"What is the value of x at the end"* are two different questions.

::: Swap the two lines
? First `x ← x * 2`, then DISPLAY(x). What is displayed now?
= 4 8 16 32 64 128. Still six numbers, but all shifted: 2 is missing and 128 is there. The position of DISPLAY decides.
:::

## Count without tracing everything

For REPEAT n TIMES with + the same step: *start + n × step*.

::: Jump to the end
? x starts at 7, and then 20 times: x ← x + 3
7 + 20 × 3
= 67
:::

For REPEAT UNTIL: how many steps until the border is reached or jumped over?

::: Rounded up
? x starts at 5. REPEAT UNTIL (x > 30): x ← x + 4. How many trips, and what is x?
From 5 up to over 30 we need more than 25. 25 ÷ 4 is 6.25, so 7 trips.
5 + 7 × 4 = 33
= 7 trips, x = 33
:::

## Patterns that you should recognize at once

| Pattern | Start | In the loop |
| sum | `s ← 0` | `s ← s + i` |
| product | `p ← 1` | `p ← p * i` |
| counter | `n ← 0` | `n ← n + 1` in an IF |
| maximum | `m ← list[1]` | IF larger, `m ← …` |

::: Why 1 for the product?
? What happens with p ← 0?
= 0 times anything stays 0. This is one of the most frequent errors in the answer choices.
:::

```csp
p ← 1
i ← 1
REPEAT 5 TIMES {
  p ← p * i
  i ← i + 1
}
DISPLAY(p)
---
120
```

That is 1 × 2 × 3 × 4 × 5. If the two lines in the loop were swapped, i would already be 2 the first time: 2 × 3 × 4 × 5 × 6 = 720.

## A loop inside a loop

The inner one runs *completely* for each single trip of the outer one. So **multiply**.

::: Robot steps
? How many moves and how many turns?
```csp norun
REPEAT 6 TIMES {
  REPEAT 4 TIMES {
    MOVE_FORWARD()
  }
  ROTATE_RIGHT()
}
```
MOVE: 6 × 4 = 24. ROTATE stands only in the outer one: 6.
= 24 moves and 6 turns
:::

Watch the closing braces: they decide what belongs to which loop.

```csp
n ← 0
i ← 1
REPEAT 4 TIMES {
  REPEAT i TIMES {
    n ← n + 1
  }
  i ← i + 1
}
DISPLAY(n)
---
10
```

Here the inner loop is a little longer each time: 1 + 2 + 3 + 4. Then you *add* instead of multiplying.

## Infinite loops

Check two things: does the variable of the condition **change** in the loop? And does it move **toward** the border, and does it *hit* it?

::: Which one never ends?
? (a) n ← 72, UNTIL (n ≤ 0), n ← n − 8 (b) n ← 10, UNTIL (n = 0), n ← n − 3 (c) n ← 1, UNTIL (n > 50), `n ← n * 1`
(a) 72, 64, … 0: ends. (b) 10, 7, 4, 1, −2: jumps over 0. (c) always 1.
= (b) and (c)
:::

## Leaving early

In a procedure RETURN ends the loop at once, too. That is handy for searching: as soon as you have found something, you need not look any further.

```csp
PROCEDURE firstOver(nums, k) {
  FOR EACH x IN nums {
    IF (x > k) {
      RETURN(x)
    }
  }
  RETURN(-1)
}
DISPLAY(firstOver([3, 8, 12, 9], 7))
DISPLAY(firstOver([3, 5], 7))
---
8 -1
```

**Famous and unsolved:** start with any whole number. Even: halve it. Odd: times 3 plus 1. Repeat until 1. Try it with 6, then with 27 (use a computer: it takes 111 steps!). Nobody has ever been able to prove that this loop ends for *every* number.
