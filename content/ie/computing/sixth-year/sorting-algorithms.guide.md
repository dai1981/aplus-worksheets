## Four sorters at a post office

A sack with letters has to be put in order by street number. Four people do it, each in his own way, and you have to say who is best. The Leaving Certificate names bubble sort, insertion sort, the simple (selection) sort and **quicksort**. Merge sort is an extra. Here the focus is on what the first look at sorting leaves out: *why* some are quicker, and *when*.

## Quicksort, looked at closely

*Choose one, the smaller ones to the left, the larger ones to the right, and then the same again for each side.*

::: First item as pivot: [50, 20, 70, 10, 60, 80, 40]
? The first partition
pivot 50
smaller, in their order: [20, 10, 40]
larger: [70, 60, 80]
= [20, 10, 40] 50 [70, 60, 80]. The 50 already lies where it will stay.
:::

!draw 460 190 ; r 150 6 160 34 H+G 6 ; t 230 29 "pivot 50" 15 K ; - 190,40 110,70 K 2 ; - 270,40 350,70 K 2 ; r 30 70 160 34 H+G 6 ; t 110 93 "20 10 40: pivot 20" 13 K ; r 270 70 160 34 H+G 6 ; t 350 93 "70 60 80: pivot 70" 13 K ; - 80,104 55,134 K 2 ; - 140,104 165,134 K 2 ; - 320,104 295,134 K 2 ; - 380,104 405,134 K 2 ; r 30 134 50 34 W+G 6 ; t 55 157 "10" 15 K ; r 140 134 50 34 W+G 6 ; t 165 157 "40" 15 K ; r 270 134 50 34 W+G 6 ; t 295 157 "60" 15 K ; r 380 134 50 34 W+G 6 ; t 405 157 "80" 15 K | Read the pivots and the leaves from left to right: 10 20 40 50 60 70 80.

**Why is it quick?** At each level every item is compared about once: *n* steps. How many levels are there? If the pivot halves the list each time, seven items need three levels, a thousand need ten, a million twenty. That is log n. So n × log n altogether.

**And when is it slow?** Take [10, 20, 40, 50, 60] with the first item as pivot. On the left there is nothing, on the right all the rest. Each level removes only one item, and there are *n* levels: O(n²). It is ironic that a list which is already in order gives the worst case. Choosing the pivot at random, or as the middle one of three samples, makes this very unlikely.

## Merge sort: never brilliant, never bad

Halve until only single letters are left, then join in pairs.

::: Join [14, 33, 52] and [20, 28, 60]
? Compare the two front ones each time
14 or 20: 14
33 or 20: 20
33 or 28: 28
33 or 60: 33
52 or 60: 52
60 is left over: append it
= [14, 20, 28, 33, 52, 60], with 5 comparisons for 6 items
:::

The halving always gives log n levels, whatever the order at the beginning. So the worst case is O(n log n) too. The price is a second list of the same size.

Merge sort is also **stable**: two letters with the same number stay in the order in which they came. That matters if you sort a class list first by name and then by year. Within each year the names should stay alphabetical.

## The simple ones have their day

| | Best case | Worst case | Extra memory | Stable |
| bubble (with an early stop) | O(n) | O(n²) | none | yes |
| insertion | O(n) | O(n²) | none | yes |
| selection | O(n²) | O(n²) | none | usually not |
| merge | O(n log n) | O(n log n) | yes, n | yes |
| quick | O(n log n) | O(n²) | a little, for the calls | usually not |

**Insertion sort** deserves respect. If the list is nearly sorted, with three new letters at the end, it is quicker than quicksort. The sort that Python itself uses, *Timsort*, is a mixture of merge sort and insertion sort for exactly this reason.

**Bubble sort** has only one real advantage: it is easy to explain. If a pass goes by without a swap, stop. Without that line it goes on working on a list that has long been sorted.

## Race them

```py
def insertion(items):
  a = items[:]
  steps = 0
  for i in range(1, len(a)):
    j = i
    while j > 0:
      steps = steps + 1
      if a[j - 1] <= a[j]:
        break
      a[j - 1], a[j] = a[j], a[j - 1]
      j = j - 1
  return steps

n = 200
print("sorted:", insertion(list(range(n))))
print("backwards:", insertion(list(range(n, 0, -1))))
---
sorted: 199
backwards: 19900
```

The same algorithm, the same length, and a hundred times the work. So never judge a sort by a single test. Use at least three lists: random, already sorted, and backwards. This is a splendid small investigation for coursework: vary n, count, draw the curve, and explain its shape.

## Could it be done faster still?

For methods that *compare*, it has been proved that nobody can do better than n log n on average. The proof idea is pretty. *n* items can be in n! orders. Each comparison answers one yes-or-no question and so at best halves what is still possible. To get from n! down to 1 takes about n log n halvings.

You can only be faster if you do not compare. A postman with a wall of pigeon-holes, one for each street, throws each letter straight into its box: O(n). But for that you must know the boxes beforehand.

## Check yourself

1. Partition [35, 50, 12, 41, 9, 28] with 35 as pivot.
2. How many comparisons does it take to merge [1, 2, 3] and [7, 8, 9]?
3. A list of 5,000 names is in order, and two new ones have been added at the end. Which method?

*Answers: 1. [12, 9, 28] 35 [50, 41]. 2. Three, then the second list is simply appended. 3. Insertion sort.*
