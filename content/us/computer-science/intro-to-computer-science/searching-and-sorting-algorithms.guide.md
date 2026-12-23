## Two questions about every algorithm

*Does it give the right answer?* and *How does the work grow when the data grows?* The second question decides whether a program that works fine with 50 names is still usable with 50 million.

| | Best case | Worst case for n items | n = 1,000 |
| linear search | 1 | n | 1,000 |
| binary search | 1 | about log_2 n | 10 |
| bubble, insertion sort | n − 1 | about n^2 ÷ 2 | 500,000 |
| merge sort | about n × log_2 n | about n × log_2 n | 10,000 |

Here log_2 n means: how often can I halve n until 1 is left?

## Binary search in an exam

Write the *whole* list with its indexes, and keep a book of low, high, and mid.

!cells 10 17 19 25 36 37 57 73 91 96 | We look for 73.

| low | high | mid | value | |
| 0 | 9 | 4 | 36 | 36 < 73 → low = 5 |
| 5 | 9 | 7 | 73 | found |

::: And 25?
? Which values are compared?
mid 4: 36 → high = 3. mid (0 + 3) DIV 2 = 1: 17 → low = 2. mid 2: 19 → low = 3. mid 3: 25.<!--wrong-->
= 36, 17, 19, 25: four comparisons, the maximum for 10 items
:::

**A bug that lived for 20 years:** in Java, `(low + high) / 2` overflows if the list is gigantic, because the sum no longer fits into an int. The error sat in the official library until 2006. Overflow is not only a topic for tests!

## Bubble sort: what is sure after each pass?

After pass k the **last k** items are in their final places. So the next pass may stop one step earlier.

::: The state after two passes
? [16, 47, 10, 38, 12, 17]
Pass 1: 16 10 38 12 17 **47** (4 swaps)
Pass 2: 10 16 12 17 **38 47** (3 swaps)
= [10, 16, 12, 17, 38, 47]
:::

The number of swaps has a meaning, too: it is the number of pairs that are in the wrong order (*inversions*). An already sorted list has 0. A list that is sorted backward has the most: n × (n − 1) ÷ 2.

## Insertion sort in code

```py
a = [49, 46, 47, 11, 2]
for i in range(1, len(a)):
    v = a[i]
    j = i
    while j > 0 and a[j - 1] > v:
        a[j] = a[j - 1]
        j -= 1
    a[j] = v
    print(a)
---
[46, 49, 47, 11, 2]
[46, 47, 49, 11, 2]
[11, 46, 47, 49, 2]
[2, 11, 46, 47, 49]
```

Read it like this: take *v* out, push larger ones one place to the right, and put *v* into the gap.

::: Which is quicker here?
? The list is already sorted except for one item. Insertion sort or merge sort?
Insertion sort only has to look once for each item and move one.
= Insertion sort. That is why Python's own *sorted()* is a mixture of merge and insertion sort.
:::

## Merge sort: the levels

!tree 38_27_43_3(38_27(38,27),43_3(43,3)) | Going down it is only cut apart. The work happens on the way back up.

Going up: [27, 38] and [3, 43], then [3, 27, 38, 43].

With 8 items there are 3 levels, since 2^3 = 8. On each level all 8 items are touched once. So 8 × 3 = 24 steps. With 1,024 items: 1,024 × 10.

```py
def merge(a, b):
    out = []
    while a and b:
        if a[0] <= b[0]:
            out.append(a.pop(0))
        else:
            out.append(b.pop(0))
    return out + a + b

def msort(x):
    if len(x) < 2:
        return x
    m = len(x) // 2
    return merge(msort(x[:m]), msort(x[m:]))

print(msort([38, 27, 43, 3, 9]))
---
[3, 9, 27, 38, 43]
```

*msort* calls itself. That is called **recursion**. The line with *len(x) < 2* is the emergency brake.

## Is it worth sorting first?

::: 10,000 unsorted names
? You need (a) one search (b) 5,000 searches. Sorting costs about 130,000 steps.
(a) linear: at most 10,000. Sorting first: 130,000 + 14
(b) linear: up to 50 million. Sorting first: 130,000 + 5,000 × 14 = 200,000
= (a) do not sort (b) sort! It pays off after about 13 searches.
:::

## Compare in full sentences

In an exam it says "Compare bubble sort and merge sort." Do not only write "merge is faster." Write *when*, *why*, and *at what price*:

> Merge sort is much faster for long lists, **because** the work grows with n log n and not with n^2. **However,** it needs additional memory for the partial lists. For a short or nearly sorted list a simple method is good enough.

**Experiment:** let Python measure it with *time.perf_counter()*. Sort 1,000, 2,000, and 4,000 random numbers with your insertion sort. Does the time really become four times as long each time?
