## The pancake van

A van sells pancakes at the seaside. There is one pan, and it holds **two** pancakes. Each pancake must be fried on both sides, one minute per side. Three customers are waiting. How fast can all three be served?

::: The obvious way
Pancakes 1 and 2, both sides: 2 minutes
Pancake 3, both sides: 2 minutes
2 + 2 = 4
= 4 minutes. For the last two minutes half of the pan is empty
:::

::: A better algorithm
Minute 1: 1 front, 2 front
Minute 2: 1 back, 3 front
Minute 3: 2 back, 3 back
= 3 minutes. Same pan, same pancakes, another order
:::

Both algorithms are **correct**. Only one is **efficient**. At Key Stage 3 you are asked not just "Does it work?", but "Which of these is better, and how do you know?"

## Three ways to write the same thing

**In words:** *Ask for a number of hours. Up to two hours cost £3. Every further hour costs £2 more.*

**As a flowchart:**

!chart Start ; /Input_hours ; ?hours_≤_2? => cost_=_3 => cost_=_3_+_2_×_(hours_−_2) ; /Output_cost ; End | A car park in Whitby

**As pseudocode**, which is half English, half program:

```text
INPUT hours
IF hours <= 2 THEN
    cost = 3
ELSE
    cost = 3 + 2 * (hours - 2)
ENDIF
OUTPUT cost
```

::: Send three cars through
? 1 hour, 2 hours, 5 hours
1 and 2: £3
5: 3 + 2 × (5 − 2) = 9
= £3, £3, £9
:::

Nobody can tell you that your pseudocode is "spelt wrong". It has to be clear, that’s all. A flowchart is good when there are many **decisions**, pseudocode when there are many **steps**.

## Trace table: be the computer

```text
n = 12
steps = 0
WHILE n > 1
    IF n MOD 2 = 0 THEN
        n = n / 2
    ELSE
        n = 3 * n + 1
    ENDIF
    steps = steps + 1
ENDWHILE
OUTPUT steps
```

| n | n MOD 2 | new n | steps |
| 12 | 0 | 6 | 1 |
| 6 | 0 | 3 | 2 |
| 3 | 1 | 10 | 3 |
| 10 | 0 | 5 | 4 |
| 5 | 1 | 16 | 5 |
| 16 | 0 | 8 | 6 |
| 8, 4, 2 | 0 | 4, 2, 1 | 7, 8, 9 |

::: What does it output?
= 9
:::

This little algorithm is famous. Start with *any* whole number: does it always end at 1? Everything that has been tried did. Nobody in the world has been able to prove it.

**MOD** gives the remainder. *n MOD 2 = 0* is the programmer’s way of saying "n is even".

::: MOD practice
? a) 17 MOD 5 b) 40 MOD 8 c) How do you test whether a year number ends in 0?
17 = 3 × 5 + 2
= a) 2 b) 0 c) year MOD 10 = 0
:::

## Finding the biggest

::: Write it
? Ten friends call out their score, one after the other. You may keep only **one** number in your head. How do you find the highest?
= Keep the first one. At every new one: is it bigger than mine? Then swap. At the end say the number in your head
:::

::: A sneaky bug
? Somebody starts with *biggest = 0* instead of with the first number. When does that go wrong?
Example: temperatures −4, −7, −2
= When all numbers are negative. It answers 0, a number which was never there
:::

## What makes an algorithm a good one?

1. It is **correct**, on odd inputs too: empty, zero, two the same.
2. It **ends**.
3. It is **unambiguous**: two people would do exactly the same.
4. It does not do more work than is needed.

::: Judge
? "Shuffle the cards. If they are in order, stop. Else shuffle again."
= It is clear, and if it stops it is right. But it may take for ever. (It really has a name: bogosort)
:::
