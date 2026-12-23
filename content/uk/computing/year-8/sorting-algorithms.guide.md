## Four ways to put a hand of cards in order

Take 7 playing cards. Sort them, and watch yourself. Most people take one card after the other and push it into its place. That is **insertion sort**, and nobody taught you!

## Bubble sort: the big ones rise

Compare neighbours. Wrong order? Swap. One step on.

::: First pass with [6, 3, 8, 1]
6 and 3: swap → 3, 6, 8, 1
6 and 8: fine
8 and 1: swap → 3, 6, 1, 8
= The biggest is at the end, and stays there
:::

::: Go on until it is sorted
Pass 2: 3, 1, 6, 8
Pass 3: 1, 3, 6, 8
= Three passes for four numbers
:::

**When may you stop?** When you have gone through a whole pass *without one swap*. For a list that is already sorted that is one pass.

```py
def bubble(items):
    n = len(items)
    swapped = True
    while swapped:
        swapped = False
        for i in range(n - 1):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        n = n - 1
    return items

print(bubble([6, 3, 8, 1]))
---
[1, 3, 6, 8]
```

::: Why `n - 1` in the loop?
= Because each item is compared with the *next* one. The last has no next. And why does n get smaller? Because at the back everything is already in place
:::

## Insertion sort: on the left it is always tidy

::: [5, 2, 9, 4], where the line | separates the sorted part
5 | 2, 9, 4
2, 5 | 9, 4
2, 5, 9 | 4
2, 4, 5, 9 |
= After each step there is one more on the left
:::

::: Which method is it?
? After some steps the list looks like this: a) [2, 6, 7, 1, 9, 3] from [7, 2, 6, 1, 9, 3] b) [2, 6, 1, 7, 3, 9] from the same start
= a) insertion: the first three are sorted, behind them nothing has moved. b) bubble, one pass: the 9 is at the back
:::

## Merge sort: divide, then zip

Merging two *sorted* piles is easy. You only ever compare the two top cards.

::: Zip [2, 7, 8] and [1, 5, 9]
2 or 1 → 1; 2 or 5 → 2; 7 or 5 → 5; 7 or 9 → 7; 8 or 9 → 8; and the 9 is left over
= [1, 2, 5, 7, 8, 9], with 5 comparisons
:::

Merge sort uses that cunningly. It splits until every pile has only *one* card (one card is always sorted!), and then zips them together.

!draw 440 210 ; r 130 6 180 30 L+K 5 ; r 60 50 140 30 L+K 5 ; r 240 50 140 30 L+K 5 ; r 44 92 40 28 Y+K 5 ; r 96 92 40 28 Y+K 5 ; r 304 92 40 28 Y+K 5 ; r 356 92 40 28 Y+K 5 ; r 60 134 140 30 H+K 5 ; r 240 134 140 30 H+K 5 ; r 130 176 180 30 H+K 5 ; t 220 26 "8 2 5 1" 16 ; t 130 70 "8 2" 16 ; t 310 70 "5 1" 16 ; t 64 111 "8" 15 ; t 116 111 "2" 15 ; t 324 111 "5" 15 ; t 376 111 "1" 15 ; t 130 154 "2 8" 16 ; t 310 154 "1 5" 16 ; t 220 196 "1 2 5 8" 16 | Blue: splitting. Yellow: single. Green: zipping together.

## Which one is quicker?

| Items | Bubble or insertion, at worst about | Merge, about |
| 10 | 45 | 25 |
| 1,000 | 500,000 | 9,000 |
| 1,000,000 | 500,000,000,000 | 19,000,000 |

::: Where does the 45 come from?
9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45
= 9 comparisons in the first pass, then 8, then 7 …
:::

For a class list it is all the same. For all the parcels of a delivery firm it is the difference between a blink and several days.

::: Each has its strength
? Match: *bubble, insertion, merge* with a) nearly sorted, small lists; cards in your hand b) huge lists; needs extra space c) easy to understand, hardly ever used in earnest
= insertion a, merge b, bubble c
:::

## What does your computer really do?

`sorted()` in Python uses **Timsort**: it looks for stretches that are already in order, tidies short ones with *insertion*, and joins them by *merging*. So both of your algorithms live on inside it.

::: Compare by measuring
? How would you compare two methods fairly?
= Same data, same computer; several sizes (100, 1,000, 10,000); random, already sorted, and sorted backwards; count the comparisons, or stop the time, several times
:::

## Try it unplugged

Six people of different height, one pair of scales or a tape measure: only two may be compared at a time. One counts out loud. Who needs fewer comparisons, the bubble team or the merge team?
