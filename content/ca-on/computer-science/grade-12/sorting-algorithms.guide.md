## Same cards, four characters

Give four people the same shuffled cards and the same task. One swaps neighbours until everything is quiet. One takes card after card and pushes it into place. One keeps cutting the pile in half. And one picks a card and says: “Smaller to the left, larger to the right.” These are bubble, insertion, merge and quick sort.

## Quick sort: one card decides

Take 40 as the pivot in [40, 12, 77, 31, 58, 6].

!cells list: 40! 12 77 31 58 6 / split: 12 31 6 40* 77 58 / left: 6 12* 31 40* 77 58 / right: 6* 12* 31* 40* 58* 77* noidx

After the split, 40 is at its **final** place, for good. The two sides are still untidy, so each side is sorted in the same way, with its own pivot. A side with one card or none is done: that’s the base case.

```py
def quick(a):
    if len(a) <= 1:
        return a
    p = a[0]
    left = [x for x in a[1:] if x < p]
    right = [x for x in a[1:] if x >= p]
    return quick(left) + [p] + quick(right)

print(quick([40, 12, 77, 31, 58, 6]))
---
[6, 12, 31, 40, 58, 77]
```

Look at the signs: < on one side, >= on the other. With <= and >= a second 40 would appear twice. With < and > it would vanish.

## When quick sort is slow

If the list is already sorted and the pivot is always the first item, the left side is empty every time. The list gets shorter by only one, not by half. That gives O(n²).

| | Depth for n = 1024 | Work |
| pivot in the middle each time | about 10 levels | n log n |
| pivot at the edge each time | 1023 levels | n² |

Real programs choose a random pivot or the middle one of three. Then the bad case is still possible but very unlikely.

## Merge sort: no surprises

Merge sort always cuts exactly in half, so it’s O(n log n) for **every** list. The real work happens on the way back:

```py
def merge(a, b):
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]

print(merge([12, 31, 77], [6, 40, 58]))
---
[6, 12, 31, 40, 58, 77]
```

The last line is the one people forget. When one list is used up, the rest of the other has to be added.

## What does “stable” mean?

You have a list sorted by first name. Now you sort it by grade. In a **stable** sort, students in the same grade stay in the order of their first names. Merge and insertion sort are stable, and so is Python’s own. The usual quick sort isn’t. It’s that <= in the merge function that keeps the promise: at a tie, take the one from the left.

## The table to know for ICS4U

| Sort | Best | Average | Worst | Extra memory | Stable? |
| bubble, with an early stop | n | n² | n² | no | yes |
| insertion | n | n² | n² | no | yes |
| selection | n² | n² | n² | no | not usually |
| merge | n log n | n log n | n log n | n | yes |
| quick | n log n | n log n | n² | little | not usually |

Don’t learn it by heart line by line. Understand two things: a simple sort looks at pairs (n²), and a clever one halves (n log n). The rest follows.

::: Which one would you take?
? A phone sorts 200 new messages into 50000 that are already in order
Nearly everything is sorted
Sort the 200, then merge the two lists once
= One merge: about 50200 steps
:::

## Sort for the fewest moves

Take ten books of different heights. Moving a book is hard work, comparing two is easy. Which sort moves the fewest? (Selection sort: at most nine swaps.) So its poor place in the table isn’t the whole story. “Best” always depends on **what is expensive**.
