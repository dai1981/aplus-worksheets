## Why sort at all?

Sorted things are quick to search. So computers sort all the time: messages by date, songs by name, results by points. Take seven playing cards in your hand and watch yourself: how do *you* do it?

## Bubble sort

Compare two **neighbors**. Wrong order? Swap. Then the next pair. One walk through the list is called a **pass**.

!cells 5! 2! 4 1 / 2 5! 4! 1 / 2 4 5! 1! / 2 4 1 5* noidx | First pass on [5, 2, 4, 1]: the largest number "bubbles" to the end.

After pass 1 the largest is in its place, after pass 2 the second largest, and so on.

| After pass | List | Swaps |
| 1 | 2, 4, 1, **5** | 3 |
| 2 | 2, 1, **4, 5** | 1 |
| 3 | 1, **2, 4, 5** | 1 |
| 4 | no swap: finished | 0 |

```py
a = [5, 2, 4, 1]
swapped = True
while swapped:
    swapped = False
    for i in range(len(a) - 1):
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
            swapped = True
    print(a)
---
[2, 4, 1, 5]
[2, 1, 4, 5]
[1, 2, 4, 5]
[1, 2, 4, 5]
```

The variable *swapped* is a **flag**. It tells us when nothing had to be done any more.

::: One pass by yourself
? First pass on [9, 3, 7, 12, 6]. What is the list, and how many swaps?
9 > 3 swap: 3 9 7 12 6. 9 > 7 swap: 3 7 9 12 6. 9 < 12 no. 12 > 6 swap: 3 7 9 6 12.
= [3, 7, 9, 6, 12] with 3 swaps
:::

**Do not sort too much!** One pass does *not* sort the whole list.

## Insertion sort

This is what most people do with cards. On the left there is a sorted part. Take the next card and push it to the left until it fits.

!cells 6* 3! 8 2 / 3* 6* 8! 2 / 3* 6* 8* 2! / 2* 3* 6* 8* noidx | Green: sorted. Orange: the next one to insert.

::: After three items
? Insertion sort on [40, 5, 6, 42, 4]. What is the list after the first *three* items have been inserted? (The first one counts as sorted.)
Only 40, 5, 6 are in order now. 42 and 4 have not been touched.
= [5, 6, 40, 42, 4]
:::

It is great for lists that are *nearly* sorted: hardly anything has to move.

## Merge sort: divide and conquer

Cut the list in half, again and again, until there is only one item in each piece. (One single item is always sorted!) Then **merge** the pieces: look only at the two *front* items and take the smaller one.

!draw 364 200 ; r 122 6 120 32 #eaf4ec+G 6 ; t 182 28 "6 3 8 2" 16 ; > 160,38 100,62 O ; > 204,38 264,62 O ; r 60 64 70 32 #eaf4ec+G 6 ; t 95 86 "6 3" 16 ; r 234 64 70 32 #eaf4ec+G 6 ; t 269 86 "8 2" 16 ; > 95,96 95,118 B ; > 269,96 269,118 B ; r 60 120 70 32 #cfe8fb+B 6 ; t 95 142 "3 6" 16 ; r 234 120 70 32 #cfe8fb+B 6 ; t 269 142 "2 8" 16 ; > 100,152 160,170 B ; > 264,152 204,170 B ; r 122 170 120 28 #dcefe3+G 6 ; t 182 190 "2 3 6 8" 16 | Split (orange), then merge the sorted pieces (blue).

::: Merge by hand
? Merge [3, 6, 11] and [2, 8, 9].
Front 3 and 2: take 2. Front 3 and 8: take 3. 6 and 8: 6. 11 and 8: 8. 11 and 9: 9. Then 11 is left.
= [2, 3, 6, 8, 9, 11] with only 5 comparisons
:::

**Beware:** do not just hang the lists together: [3, 6, 11, 2, 8, 9] is not merged.

## Which one is fastest?

Double the list. What happens to the work?

| Items | Bubble, insertion (worst, about) | Merge (about) |
| 10 | 50 | 30 |
| 100 | 5,000 | 700 |
| 1,000 | 500,000 | 10,000 |
| 1,000,000 | 500 billion | 20 million |

With bubble sort *twice* as many items mean *four* times the work. With a million items bubble sort takes hours and merge sort less than a second.

| | good | bad |
| bubble | easy to understand | slow |
| insertion | quick on small or nearly sorted lists | slow on large ones |
| merge | fast on large lists | needs extra memory for the pieces |

::: Count the comparisons
? How many comparisons does the *first* pass of a bubble sort make in a list of 8? And all passes together, if each one stops one place earlier?
8 items have 7 neighbor pairs. 7 + 6 + 5 + 4 + 3 + 2 + 1
= 7 and 28
:::

## Which sort was at work?

You see a list after some steps: [2, 5, 9, 4, 1, 7], and it began as [9, 2, 5, 4, 1, 7]. The first three are sorted, and the rest is untouched. That is *insertion* sort. With bubble sort the largest (9) would be at the *end*.

**With real cards:** shuffle ten cards. Sort them once with bubble and once with merge sort, and let somebody count the comparisons. The difference is already there with ten!
