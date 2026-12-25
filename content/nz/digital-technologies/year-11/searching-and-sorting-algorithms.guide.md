## Is it worth sorting?

A seed bank has 50 000 packets of native seeds in boxes. Somebody wants to know if there is any ngutukākā. Search through all? Or sort first and then search in a clever way? It depends on **how often** they will ask. That is the question behind this whole unit.

## Searching, counted

| Items | Linear, on average | Binary, at worst |
| 100 | 50 | 7 |
| 50 000 | 25 000 | 16 |
| 1 000 000 | 500 000 | 20 |

::: Where do 16 looks come from?
? Halve 50 000 until only 1 is left.
= It takes 16 halvings, since 2 multiplied by itself 16 times is 65 536, and with 15 it is only 32 768
:::

::: One search on paper
? Find 61 in 5, 12, 19, 23, 38, 44, 57, 61, 70, 86.
/ Places 0 to 9, middle (0 + 9) ÷ 2, rounded down: 4. There is 38, too small.
/ Places 5 to 9, middle 7: there is 61.
= Two looks
? And 44?
= 38, then 61 (too big), then places 5 to 6, middle 5: 44. Three looks
:::

## Bubble sort: write down one pass

!cells Start: 28 9 41 17 30 / After_pass_1: 9 28 17 30 41* / After_pass_2: 9 17 28 30* 41* noidx | Green is in its final place

::: Careful
? After pass 2 everything is in order. Does the program stop?
= Not yet. It does a third pass, and as there was no swap, it stops. Only a pass **without** a swap is proof
:::

## Insertion sort: the front is in order

!cells 28* 9 41 17 30 / 9* 28* 41 17 30 / 9* 28* 41* 17 30 / 9* 17* 28* 41* 30 / 9* 17* 28* 30* 41* noidx

If a list is **nearly** sorted, this is hard to beat. Ten new packets among 50 000 that are in order: ten insertions.

## Merge sort: split and zip

::: Join
? [9, 28, 41] and [17, 30].
= 9 (9 or 17), 17 (28 or 17), 28 (28 or 30), 30 (41 or 30), 41. Four comparisons
:::

```py
def merge(a, b):
    out = []
    while a and b:
        if a[0] <= b[0]:
            out.append(a.pop(0))
        else:
            out.append(b.pop(0))
    return out + a + b

def merge_sort(items):
    if len(items) <= 1:
        return items
    middle = len(items) // 2
    return merge(merge_sort(items[:middle]), merge_sort(items[middle:]))

print(merge_sort([28, 9, 41, 17, 30]))
---
[9, 17, 28, 30, 41]
```

## The bill

| Numbers | Bubble, comparisons | Merge, about |
| 1000 | 500 000 | 10 000 |
| 50 000 | 1250 million | 780 000 |

::: Work out the bubble
? For n numbers it is about n × n ÷ 2. For 50 000?
= 50 000 × 50 000 ÷ 2 = 1 250 000 000
? At 10 million comparisons a second?
= 125 seconds against less than a tenth of a second
:::

Merge sort pays with **space**: it needs a second list. On a small sensor that can decide the matter.

## Back to the seeds

::: When does sorting pay?
? Sorting costs 780 000 steps, once. Linear search costs 25 000 a time, binary 16. From how many searches is sorting worth it?
= 780 000 ÷ 25 000 is about 31. From the 32nd question on you save, and a lot
:::

An answer like that, with the numbers and a condition ("if they ask more than about thirty times"), shows that you have understood it. "Merge sort is the best" does not.

## At home

How do your parents sort their papers, the workshop, the spices? Find a place where linear search is quite all right, and one where sorting would pay. Reckon it out: minutes for sorting against seconds per search.

## Try it yourself

1. How many looks does binary search need for 86 in the list above?
2. Give a list of 5 numbers for which insertion sort does no work at all, and one for which it does the most.
3. Measure: let Python sort 5000 random numbers with your own bubble sort and with *sorted()*. Use the *time* module.
