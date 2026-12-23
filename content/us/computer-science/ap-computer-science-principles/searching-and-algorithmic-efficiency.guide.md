## Efficiency is counted in steps, not in seconds

A fast laptop beats an old one even with a bad algorithm. So you do not measure seconds, but ask: **how does the number of steps grow when the input grows?**

## Linear search

```csp
PROCEDURE find(aList, x) {
  i ← 1
  REPEAT LENGTH(aList) TIMES {
    IF (aList[i] = x) {
      RETURN(i)
    }
    i ← i + 1
  }
  RETURN(0)
}
DISPLAY(find([9, 4, 7, 4], 4))
DISPLAY(find([9, 4, 7, 4], 5))
---
2 0
```

- Best case: 1 step. Worst case: **all n** (last place or not there).
- Works with *any* list.

## Binary search

Requires a **sorted** list. Look in the middle, throw half away, and again.

::: Search for 31
? [4, 9, 12, 17, 20, 26, 31, 38, 45]
Middle: 20. Too small → right half: 26, 31, 38, 45
Middle (left one of the two): 31. Found!
= 2 steps instead of 7
:::

::: At most how many steps?
? 84,691 elements
2^16 = 65,536 is too few, 2^17 = 131,072 is enough
= 17. Find the first power of two that is *larger* than the number.
:::

| Elements | Linear (worst) | Binary (worst) |
| 10 | 10 | 4 |
| 1,000 | 1,000 | 10 |
| 1,000,000 | 1,000,000 | 20 |
| 1,000,000,000 | 1,000,000,000 | 30 |

*Whenever the list doubles, linear needs twice as many steps, and binary just **one** more.*

::: A trap
? A list has 1,307 elements "in no particular order." Worst case with a linear search? And with binary search?
= 1,307. Binary search is **not allowed** here. Read the little words "sorted" and "no particular order."
:::

## Reasonable or unreasonable?

- **Reasonable** time: the steps grow like a *polynomial*: n, n^2, n^3 … also constant or like log n.
- **Unreasonable** time: they grow *exponentially* or as a *factorial*: 2^n, n!

!graph 200 1100 n:10 n²:100 n³:1000 2ⁿ:1024 | At n = 10 there is hardly any difference between n³ and 2ⁿ.

::: Now with n = 30
? n^3 and 2^n
30 × 30 × 30 = 27,000
2^30 is about 1,074,000,000
= The exponential one is 40,000 times as large. With each further element it doubles again. A computer twice as fast only gains *one* more element!
:::

::: From a table to the class
? n = 10, 20, 30 needs (a) 50, 100, 150 steps (b) 100, 400, 900 (c) 1,024, 1,048,576, …
(a) equal steps up: n. (b) twice as large → four times: n². (c) + 10 → times 1,024: 2ⁿ
= (a) and (b) reasonable, (c) unreasonable
:::

## Heuristics: good enough

A delivery driver with 20 stops has 20! possible routes, more than 2 × 10^18. No computer tries them all. Therefore: *"always drive to the nearest stop next."* That takes a moment and usually gives a good route, but not always the best one.

**A heuristic** gives a solution that is *good enough* when finding the best one would take too long. It guarantees nothing.

## Decision, optimization, undecidable

| | Question | Example |
| **decision problem** | yes or no? | Is there a route under 50 miles? |
| **optimization problem** | which is the best? | What is the shortest route? |
| **undecidable problem** | no algorithm gives a right answer *in every case* | Will any given program stop at some time? (*halting problem*) |

**Undecidable is not "very slow."** It has been *proved* that there can be no such algorithm: not with faster computers, not in a thousand years. But for *some* inputs one may very well be able to answer. The program `DISPLAY(1)` stops, that is easy.

::: Put them into the right drawer
? (a) needs 2ⁿ steps (b) is solved with a heuristic (c) nobody can ever write a program that is right for all inputs
= (a) unreasonable, but solvable (b) approximate solution (c) undecidable
:::

## Correct first, then fast

Two algorithms can both be correct and yet differ in efficiency. *You cannot see that from one test.* You find out by formal reasoning, or by running them with inputs of growing size.

::: Is sorting worth it?
? Sorting costs 20,000 steps. A linear search takes 1,000 steps on average, a binary one 10. From how many searches on does sorting pay off?
k × 1,000 against 20,000 + k × 10
20,000 ÷ 990 is about 20.2
= from 21 searches on. For one single search it would be a waste.
:::

**Guessing game:** somebody thinks of a number from 1 to 1,000. You ask, "Is it larger than …?" How many questions do you need at most? *(10.)* And how many if your friend may lie *once*? A hard puzzle!
