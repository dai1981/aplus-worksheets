## Fast on your laptop, useless in Toronto

You write a program that finds two people with the same birthday in your class of 30. It takes no time at all. Then somebody runs it on the nearly three million residents of Toronto, and it’s still running next week. Nothing about the code has changed. Only n has.

**Big O** describes how the work grows when the input grows. It doesn’t tell you how many seconds something takes.

## Double the input. What happens?

That one question tells the classes apart.

| Class | Name | n doubles, so the work… | Typical |
| O(1) | constant | stays the same | nums[5], push, pop |
| O(log n) | logarithmic | grows by one step | binary search |
| O(n) | linear | doubles | find the largest |
| O(n log n) | linearithmic | a little more than doubles | merge sort |
| O(n²) | quadratic | is 4 times as much | every pair, bubble sort |
| O(2ⁿ) | exponential | is squared | every subset |

For an exponential algorithm it’s more telling to ask what *one* extra item does: it doubles the work.

## Count instead of guessing

```py
def pairs(n):
    steps = 0
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
    return steps

for n in [10, 20, 40]:
    print(n, pairs(n))
---
10 45
20 190
40 780
```

The exact number is n(n − 1)/2. From 20 to 40 it goes up by a factor of about 4. So it’s O(n²), although it does only half of all pairs.

## Why may we throw things away?

Suppose an algorithm needs 3n² + 50n + 200 steps.

| n | 3n² | 50n | 200 |
| 10 | 300 | 500 | 200 |
| 1000 | 3000000 | 50000 | 200 |

For small n the “unimportant” terms lead. For large n the square wins by so much that the rest hardly shows. Keep the fastest-growing term and drop its factor: O(n²).

That also means: for ten items Big O says next to nothing. A simple O(n²) sort can beat merge sort on a short list.

## Reading code: three rules

1. **One after the other: add**, and keep the larger one. A loop and then another loop is O(n) + O(n) = O(n).
2. **One inside the other: multiply.** A loop over n in a loop over n is O(n²).
3. **Cut in half each time: log n.** A while loop with n = n // 2.

::: What is it?
? for i in range(n): then inside, k = n and while k > 1: k = k // 2
The outer loop runs n times
The inner one halves: log n
One is inside the other, so multiply
= O(n log n)
:::

Watch out for loops that you can’t see. `if x in some_list` searches the list. Inside a loop over n that makes O(n²).

## Pay with memory

Back to the birthdays. If you remember what you’ve seen, one pass is enough:

```py
def first_repeat(days):
    seen = set()
    for d in days:
        if d in seen:
            return d
        seen.add(d)
    return None

print(first_repeat(["03-14", "11-02", "07-01", "11-02"]))
---
11-02
```

The nested loops compared O(n²) pairs and needed no extra memory. This needs only O(n) steps, but also O(n) memory for the set. **Time against space** is one of the oldest bargains in computer science.

## Best, average, worst

Linear search can be lucky (first item) or unlucky (last item, or not there). If nobody says which case is meant, give the **worst case**. It’s a promise: it never gets slower than this.

## Measure it yourself

Time a sort of your own for 1000, 2000 and 4000 random numbers with time.perf_counter(). Divide each time by the one before. Close to 4? Quadratic. A little over 2? Probably n log n. Then sort a list that is *already* in order. If your numbers change a lot, you’ve found the difference between the average and the best or worst case, in your own data.
