## Quick sort: the headmaster in the playground

"You there, in the middle!" He picks out one pupil, the **pivot**. "All who are smaller go to his left, all who are taller to his right." The pivot now stands *exactly in his final place*. Then the same for the left group, the same for the right one.

::: [24, 7, 31, 15, 42, 9], pivot = first item
24: smaller 7, 15, 9; larger 31, 42 → [7, 15, 9] **24** [31, 42]
7: smaller none; larger 15, 9 → **7** [15, 9]
15: smaller 9 → [9] **15**
31: larger 42 → **31** [42]
= 7, 9, 15, 24, 31, 42
:::

::: How do I show it so that I get marks?
= One row for each round, pivots underlined, and once a pivot always in the same place. Say at the start which one you take ("I take the first in each case")
:::

### In place, with two pointers

This is how exam boards like to have it. *left* and *right* walk towards one another; when they stand wrongly to each other, swap.

```text
while left != right
    if (items[left] > items[right]) AND left < right then swap, change direction
    …
```

::: [5, 9, 1, 6] with 5 as the pivot
5 9 1 **6**: 5 < 6, fine; right moves in
5 9 **1** 6: 5 > 1, swap → 1 9 5 6; now the left one moves
1 **9** 5 6: 9 > 5, swap → 1 5 9 6; now the right one moves; they meet at 5
= 1 | 5 | 9 6. Everything left of the 5 is smaller, everything right of it larger, without a second list
:::

## Why O(n log n), and when O(n²)?

**Good:** the pivot halves the list each time. log₂ n rounds, in each one n comparisons.

**Bad:** the pivot is always the smallest or the largest. Then only *one* drops out per round.

::: Which list is the worst for "first item as pivot"?
? n = 6
5 + 4 + 3 + 2 + 1 = 15
= One that is *already sorted*! What a joke. The cure: take a random one, or the middle of the first, last and middle item
:::

```py
def quick(items):
    global count
    if len(items) <= 1:
        return items
    pivot = items[0]
    count += len(items) - 1
    small = [x for x in items[1:] if x < pivot]
    large = [x for x in items[1:] if x >= pivot]
    return quick(small) + [pivot] + quick(large)

count = 0
quick([4, 2, 6, 1, 3, 5, 7])
print("lucky:", count)
count = 0
quick([1, 2, 3, 4, 5, 6, 7])
print("sorted:", count)
---
lucky: 10
sorted: 21
```

::: Check the 10
First round 6; then two lists of 3: 2 + 2 = 4
6 + 4 = 10
= Right. And 6 + 5 + 4 + 3 + 2 + 1 = 21
:::

## Merge sort in the notation of an A level

```text
function mergeSort(list)
    if list.length <= 1 then return list endif
    mid = list.length DIV 2
    left = mergeSort(list[0 .. mid - 1])
    right = mergeSort(list[mid .. list.length - 1])
    return merge(left, right)
endfunction
```

::: Prove that there are at most n comparisons in each round of merging
= Each comparison puts *one* item into the result list. In a round n items are put in altogether, so there can be no more than n comparisons. And there are log₂ n rounds, as the length doubles each time: O(n log n), *always*
:::

::: Merge or quick?
? a) A phone with little memory. b) Data on magnetic tape, which can only be read from front to back. c) It must *never* take long, not even in the worst case.
= a) quick (in place) b) merge c) merge
:::

## Bubble and insertion: what is new at A level

::: How many comparisons does bubble sort need at worst?
(n − 1) + (n − 2) + … + 1 = {n(n − 1)//2}
? n = 100
100 × 99 ÷ 2 = 4,950
= 4,950
:::

::: Insertion on a list where every item is at most 3 places from its goal?
= At most 3 shifts each: O(3n), so O(n). That is why real libraries use insertion for short or nearly sorted pieces
:::

**Stable** means: equal items keep their order. If you sort a list first by name and then by class, the names within a class stay in order, but *only* with a stable method.

| | Average | Worst | Extra memory | Stable? |
| bubble | O(n²) | O(n²) | O(1) | yes |
| insertion | O(n²) | O(n²) | O(1) | yes |
| merge | O(n log n) | O(n log n) | O(n) | yes |
| quick | O(n log n) | O(n²) | O(log n) | no |

**Tony Hoare** thought up quick sort in 1959, aged 25, as a visiting student in Moscow. He wanted to sort Russian words for a translation program. Back in England he bet his boss sixpence that he knew a faster way than the usual one, and won.

::: Can it be done faster than n log n at all?
? With 3 items there are 6 possible orders. How many yes/no questions are needed at least?
2 questions tell 4 cases apart, 3 questions 8
= 3. In general you need log₂(n!) questions, and that grows like n log n. So with *comparing* alone it can’t be done any faster: that has been proved
:::
