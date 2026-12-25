## What you have to know for the Leaving Cert

The specification names them: linear and binary **search**, and the simple (selection) sort, insertion sort, bubble sort and **quicksort**. The lesson above also shows merge sort. It is not on the list, but it is a beautiful idea and worth ten minutes. For each you should be able to do three things: carry it out on paper, recognise it in code, and say how it behaves when the list grows.

## Searching

| | Linear | Binary |
| Idea | one after the other | look in the middle, throw away half |
| Needs a sorted list? | no | **yes** |
| 1,000 items, worst case | 1,000 looks | 10 looks |
| 1,000,000 items, worst case | 1,000,000 looks | 20 looks |

Every time the list *doubles*, binary search needs just **one** more look. That is the whole secret.

::: Look for 61
? In [8, 15, 22, 34, 47, 61, 70, 88, 93]
nine items, indexes 0 to 8, the middle is 4: there is 47, too small
now 5 to 8. The middle, rounded down, is 6: there is 70, too big
now only 5: there is 61
= Found with three looks.
:::

State the rule for the middle that you use (rounding down), and stick to it. Most wrong answers come from changing it on the way.

If the list is *not* sorted and you search only once, do not sort it first. Sorting costs more than one linear search.

## Three simple sorts

Start each time with 7 4 9 2.

**Selection sort:** find the smallest of the rest, swap it to the front.

!cells noidx start: 7 4 9 2 / 1: 2* 4 9 7~ / 2: 2* 4* 9 7 / 3: 2* 4* 7* 9* | Few swaps, but always the same number of comparisons.

**Insertion sort:** take the next one and push it into its place among the sorted ones, like cards in your hand.

!cells noidx start: 7* 4 9 2 / 1: 4* 7* 9 2 / 2: 4* 7* 9* 2 / 3: 2* 4* 7* 9* | Very quick if the list is nearly in order already.

**Bubble sort:** compare neighbours, swap if they are the wrong way round. After each pass the largest has reached the end.

!cells noidx start: 7 4 9 2 / pass_1: 4 7 2 9* / pass_2: 4 2 7* 9* / pass_3: 2* 4* 7* 9* | Easy to program, slow to run.

All three need about *n × n* steps. For twice as many items it takes four times as long.

## Quicksort

Tony Hoare thought of it around 1960. Choose one item, the **pivot**. Put everything smaller on its left, everything larger on its right. The pivot is now in its final place, and nobody has to touch it again. Then do the same with the left part and with the right part.

::: Pivot = first item
? Sort [40, 22, 75, 13, 58, 31]
Pivot 40: smaller [22, 13, 31], larger [75, 58]
Left part, pivot 22: smaller [13], larger [31]
Right part, pivot 75: smaller [58], larger nothing
Put it together: 13, 22, 31, 40, 58, 75
= Two levels of splitting were enough.
:::

```py
def quicksort(items):
  if len(items) <= 1:
    return items
  pivot = items[0]
  small = [x for x in items[1:] if x < pivot]
  large = [x for x in items[1:] if x >= pivot]
  return quicksort(small) + [pivot] + quicksort(large)

print(quicksort([40, 22, 75, 13, 58, 31]))
---
[13, 22, 31, 40, 58, 75]
```

The function calls *itself*. That is **recursion**, and the first two lines make sure that it stops.

When is it slow? If the pivot always lands at the edge. With the first item as pivot, a list that is *already sorted* is the worst case: each split takes away only one item. A pivot from the middle or a random one avoids that.

## Merge sort in one paragraph

Cut the list in half, and again, until there are single items. Then join them in pairs, always taking the smaller of the two at the front. It is never slow, but it needs a second list for the joining.

## Which one?

| Case | Choice |
| 8 items | any of them |
| nearly sorted, a few new ones at the end | insertion sort |
| a million, no special order | quicksort or merge sort |
| you are writing a real program | `sorted(items)`: it has been tested for years |

## Count, do not guess

Add a counter to your code and count the comparisons for lists of 100, 200 and 400. For bubble sort without a shortcut they are 4,950, then 19,900, then 79,800. Do you see the *four times*? In the exam, a table like that with one sentence about it is a complete argument.

## Check yourself

1. How many looks does binary search need at most for 500 items?
2. First pass of bubble sort on [5, 1, 8, 3]: what does the list look like?
3. Partition [30, 45, 12, 27, 60] with 30 as pivot.

*Answers: 1. Nine, since 2 × 2 × … nine times is 512. 2. [1, 5, 3, 8]. 3. [12, 27], 30, [45, 60].*
