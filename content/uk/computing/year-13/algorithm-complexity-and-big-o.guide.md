## Counting, not timing

"My program takes 3 seconds" says something about your laptop. **Big O** says something about the *algorithm*: what happens to the work when there is ten times as much data?

::: Count the steps
```text
total = 0                      1
for i = 0 to n - 1             n times
    total = total + a[i]           1
next i
for i = 0 to n - 1             n times
    for j = 0 to n - 1             n times
        print(a[i] * a[j])             1
    next j
next i
```
? How many steps, and what is the Big O?
1 + n + n × n
= n² + n + 1, so **O(n²)**
:::

**Two rules:** keep only the fastest-growing term; throw away constant factors.

::: Why may you do that?
? For n = 1,000: how much of the total is n²?
1,000,000 + 1,000 + 1 = 1,001,001
= 99.9%. With growing n the rest doesn’t matter
:::

::: Simplify
? a) 5n + 200 b) 3n² + 90n c) 7 d) n log n + n e) 2ⁿ + n¹⁰
= a) O(n) b) O(n²) c) O(1) d) O(n log n) e) O(2ⁿ)
:::

## How bad does it get?

A computer does a thousand million steps a second.

| n | log₂ n | n | n log₂ n | n² | 2ⁿ |
| 10 | 3 | 10 | 33 | 100 | 1,024 |
| 50 | 6 | 50 | 280 | 2,500 | 13 days |
| 1,000 | 10 | 1,000 | 10,000 | 1 ms | – |
| 1,000,000 | 20 | 1 ms | 20 ms | 17 minutes | – |

!draw 440 210 ; - 40,185 420,185 K 2 ; - 40,185 40,12 K 2 ; c R 3 "M40 184 C120 182 165 150 185 14" ; c O 3 "M40 185 Q200 175 290 14" ; c G 3 "M40 185 Q220 140 390 40" ; c B 3 "M40 185 L410 110" ; c K 3 "M40 180 Q90 166 410 156" ; t 212 26 "2ⁿ" 14 R ; t 318 26 "n²" 14 O ; t 400 56 "n log n" 13 G ; t 422 104 "n" 14 B ; t 410 174 "log n" 13 | Not to scale: with real sizes the red line would leave the page at once.

::: Shortcuts for thinking
= Input doubled → O(1): the same. O(log n): one step more. O(n): double. O(n²): four times. O(2ⁿ): *squared*!
:::

## Recognise it by the look

| In the code | Big O |
| no loop, one array access | O(1) |
| one loop over all | O(n) |
| a loop inside a loop | O(n²) |
| i = i DIV 2 or i = i * 2 | O(log n) |
| split in two *and* go over everything | O(n log n) |
| try all subsets | O(2ⁿ) |

::: Careful: not every double loop is n²
```text
for i = 0 to n - 1
    for j = 1 to 5
        print(a[i])
    next j
next i
```
5n steps
= O(n). The inner one doesn’t depend on n
:::

::: And this one?
```text
while n > 1
    n = n DIV 3
endwhile
```
= O(log n). The base doesn’t matter, as log₃ n is log₂ n times a constant
:::

::: Half a square
```text
for i = 0 to n - 1
    for j = 0 to i
```
1 + 2 + … + n = {n(n + 1)//2}
= Still O(n²): the ½ is a constant factor
:::

## Best, average, worst

| | Best | Average | Worst | Extra memory |
| linear search | O(1) | O(n) | O(n) | O(1) |
| binary search | O(1) | O(log n) | O(log n) | O(1) |
| hash table look-up | O(1) | O(1) | O(n) | |
| bubble sort | O(n) | O(n²) | O(n²) | O(1) |
| insertion sort | O(n) | O(n²) | O(n²) | O(1) |
| merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| quick sort | O(n log n) | O(n log n) | O(n²) | O(log n) |

::: Why is bubble sort only O(n) at best?
= If the list is already sorted, there is one pass with no swap, and the *swapped* flag stops it. Without that flag it would be n² here, too
:::

## Time against space

::: An example that shows both
? You are to say whether any name appears twice in a list of n names.
Way 1: compare each with each: O(n²) time, no extra memory.
Way 2: sort first: O(n log n), then look at neighbours.
Way 3: put each into a hash table and see whether it is already there: O(n) time, O(n) memory.
= You pay for speed with memory. Which is right depends on what you have too little of
:::

## A nine-marker

> *A firm has 200 customers and uses an O(n²) sort. It is growing to 2 million. Discuss.*

::: Key thoughts
200 × 200 = 40,000 steps: unnoticeable. 2,000,000 × 2,000,000 is 4 million million: over an hour.
n log n: 2,000,000 × 21 = 42,000,000: a fraction of a second.
= For small n the simple one is even better (less overhead, less memory). For large n the class decides, and no faster computer helps: one that is ten times as fast only manages about three times as much data with O(n²)
:::
