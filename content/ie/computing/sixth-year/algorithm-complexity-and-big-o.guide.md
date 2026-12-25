## Would it still work for the whole country?

You have written a program that finds two people in your year with the same birthday. For 120 people it answers at once. Then somebody asks: could you run it for everybody in Ireland, more than five million? A stopwatch on your laptop will not tell you. **Big O** will. It does not ask *how many seconds*. It asks: **if the input grows, how does the work grow with it?**

The Leaving Certificate wants you to compare algorithms by their efficiency. You will not be examined on every line of the table below, but you should be able to argue in this way.

## Compare the growth

| | Name | n = 10 | n = 100 | n = 1,000 | Example |
| O(1) | constant | 1 | 1 | 1 | look up one index |
| O(log n) | logarithmic | 4 | 7 | 10 | binary search |
| O(n) | linear | 10 | 100 | 1,000 | linear search |
| O(n log n) | | 40 | 700 | 10,000 | merge sort, quicksort on average |
| O(n²) | quadratic | 100 | 10,000 | 1,000,000 | bubble sort, comparing all pairs |
| O(2ⁿ) | exponential | 1,024 | 31 digits | 302 digits | trying every combination |

Read it by columns. At n = 10 everything is harmless. At 1,000 the last row is hopeless for ever. A faster computer does not help: a machine that is a thousand times as fast manages just **ten** more items in the same time, because 2 to the power 10 is about 1,000.

## Read it off the code

::: Four pieces
? What is the order of each?
print(names[0]): one step, however long the list is. O(1)
for x in names: print(x): once for each. O(n)
for x in names: and inside it for y in names: n times n. O(n²)
while n > 1: n = n // 2: halved each time. O(log n)
= Ask: “How often does the innermost line run?”
:::

Loops **inside** each other multiply. Loops **after** each other add up, and then only the larger one counts: n + n² is O(n²).

## Why may one leave things out?

Suppose the exact count is 3n² + 5n + 20. At n = 1,000 this is 3,000,000 + 5,000 + 20. The last two hardly matter. So only the fastest-growing part stays. And the 3? It depends on the computer and the language. It shifts the curve but does not change its shape. What is left is O(n²).

For *small* n the constants can decide, though. That is why real sorting programs switch to insertion sort for pieces of about 20 items.

## Predict the time

You have measured 4 seconds for 1,000 items. How long for 3,000?

::: Three times as many
? It depends on the order.
O(1): 4 s
O(n): 3 times, 12 s
O(n²): 3 × 3 = 9 times, 36 s
O(log n): only a tiny bit more than 4 s
= For O(n²), take the factor and square it.
:::

You can turn this round to find out what kind of algorithm you have. Measure at n and at 2n. If the time doubles, it is linear. If it is four times as long, quadratic.

## Counting proves it

```py
def pairs(n):
  steps = 0
  for i in range(n):
    for j in range(i + 1, n):
      steps = steps + 1
  return steps

for n in (120, 240, 480):
  print(n, pairs(n))
---
120 7140
240 28680
480 114960
```

Each line is about four times the one before. For five million people it would be 12.5 million million pairs. At ten million steps a second that is two weeks.

And the way out? **Sort first**, in O(n log n), and compare only neighbours. Or use a dictionary with the birthday as its key: a single pass, O(n), done in seconds. *A better algorithm beats a better computer.*

## Best, average, worst

Linear search can hit at the first try. That is the best case, and nobody plans with it. In the worst case it needs n looks. Quicksort is O(n log n) on average and O(n²) at worst. If somebody gives you a single O without further words, the worst case is usually meant.

## Space counts too

Merge sort is quick, but it needs a second list. A table of all distances between 10,000 towns answers in O(1) and needs 100 million boxes. Often you buy **time with memory**, or the other way round. Name both when you compare.

## Check yourself

1. What is the order of 7n + 200?
2. An O(n²) program takes 5 s for 2,000 items. How long for 8,000?
3. An algorithm needs 20 steps for a million items, 21 for two million. Which order?

*Answers: 1. O(n). 2. 80 s: four times the items, sixteen times the work. 3. O(log n).*
