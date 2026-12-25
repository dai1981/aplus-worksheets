## A lost jersey and a phone book

You look for jersey 23 in a heap on the floor. You pick up one after another. That is **linear search**, and in a heap nothing else is possible.

Now the jerseys hang on a rail in order from 1 to 99. You reach into the middle, see 50, and forget about the whole right side. That is **binary search**. The order does half of the work.

| | Linear | Binary |
| Needs sorted data? | no | **yes** |
| 1000 items, worst case | 1000 checks | 10 checks |
| 1 000 000 items, worst case | 1 000 000 | 20 |
| Best for | short or unsorted lists | long lists that you search often |

## Binary search, one check at a time

Look for 57 in this list. Grey is ruled out, green is checked.

!cells Check_1: 8 13 21 30 44* 57 62 75 90 / Check_2: 8~ 13~ 21~ 30~ 44~ 57 62* 75 90 / Check_3: 8~ 13~ 21~ 30~ 44~ 57* 62~ 75~ 90~ | 44 is too small: drop the left side. 62 is too large: drop the right side. Then 57 is found.

Let the computer do the bookkeeping:

```py
def find(a, x):
    lo = 0
    hi = len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        print("check", a[mid])
        if a[mid] == x:
            return mid
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(find([8, 13, 21, 30, 44, 57, 62, 75, 90], 57))
---
check 44
check 62
check 57
5
```

Two details break this program if you change them: lo **<=** hi (otherwise the last item is never checked) and mid **+ 1** (otherwise it can loop for ever).

## Three sorts, one list: 5 2 9 1

**Bubble sort** compares neighbours. After each pass the largest one left is in place.

!cells start: 5 2 9 1 / pass_1: 2 5 1 9* / pass_2: 2 1 5* 9* / pass_3: 1* 2* 5* 9* noidx

**Insertion sort** takes the next card and slides it into the part that is already sorted, as you do with a hand of cards.

!cells start: 5* 2 9 1 / insert_2: 2* 5* 9 1 / insert_9: 2* 5* 9* 1 / insert_1: 1* 2* 5* 9* noidx

**Merge sort** splits the list into single cards and then merges: always compare the two front cards and take the smaller one.

!cells single_cards: 5 2 9 1 / pairs: 2 5 1 9 / all_four: 1* 2* 5* 9* noidx

::: Merge two sorted halves
? [2, 5] and [1, 9]
2 or 1? Take 1
2 or 9? Take 2
5 or 9? Take 5
Only 9 is left
= [1, 2, 5, 9]
:::

## Which sort should you choose?

- **Nearly sorted already**, such as a list with one new name at the end: insertion sort. It hardly has to move anything.
- **Very long and messy:** merge sort. It needs extra memory, but the time grows slowly.
- **To learn the idea of a swap:** bubble sort. In real programs you will hardly ever meet it.

In daily work you’d write `a.sort()` or `sorted(a)`. Python’s own sort is a clever mix of merge sort and insertion sort. You study the simple ones to understand *why* it’s so fast.

## In the gym: be the algorithm

Eight people take a number and stand in a line. One person is the “computer” and may compare only **two** neighbours at a time. Sort the line with bubble sort and count the comparisons. Then do it again with merge sort: pairs first, then fours, then eight. Which one needs fewer comparisons? Which one needs more floor space? The second question is about memory.
