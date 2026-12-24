## Ear tags at the saleyards

Roma in Queensland has the biggest cattle saleyards in the country. In one week thousands of animals come through, each with an electronic ear tag. *Where's number 5124?* If the list's in any old order, there's only one thing to do: go through it.

| | Linear search | Binary search |
| needs | nothing | a **sorted** list |
| how | one after the other | always the middle, half falls away |
| 1,000 animals | up to 1,000 looks | up to 10 |
| 1,000,000 animals | up to 1,000,000 | up to 20 |

::: Where do the 10 and the 20 come from?
= How often can you halve 1,000 until there's 1 left? 2 to the power of 10 is 1,024. And 2 to the power of 20 is a bit more than a million
:::

## Binary search by hand

!cells 11 14 23 31 40* 52 67 75 88 | Looking for 67. The first middle is index 4.

::: Three looks
Left 0, right 8: middle 4 → 40, too small. Left 5, right 8: (5 + 8) // 2 is 6 → 67
= Found after two looks
:::

::: And 30, which isn't there?
4 → 40, too big. (0 + 3) // 2 is 1 → 14, too small. Left 2, right 3: 2 → 23, too small. 3 → 31, too big. Now left's 3, right's 2
= left > right: not there. After four looks you're sure
:::

```py
def find(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

a = [11, 14, 23, 31, 40, 52, 67, 75, 88]
print(find(a, 67), find(a, 30))
---
6 -1
```

::: Why *mid + 1* and not *mid*?
= The middle one's already been looked at. With *mid* the program can hang for ever with two left over
:::

## Three ways to line them up

**Bubble sort:** neighbours swap if they're the wrong way round.

!cells Start: 52 31 67 23 / Pass_1: 31 52 23 67* / Pass_2: 31 23 52* 67* / Pass_3: 23 31* 52* 67* noidx | After each pass one more is safe at the end.

**Insertion sort:** take the next one and push it into the sorted part, like cards in your hand.

!cells Start: 52 31 67 23 / Step_1: 31* 52* 67 23 / Step_2: 31* 52* 67* 23 / Step_3: 23* 31* 52* 67* noidx | Green is already in order.

**Merge sort:** split until there's only one in each pile. Then join two sorted piles by always taking the smaller of the two front ones.

::: Join [23, 52] and [31, 40, 67]
23 – 31 – 40 – 52 – 67
= only four comparisons, because the last one's simply left over
:::

## Which one when?

| | 1,000 animals, roughly | Good | Bad |
| bubble | 500,000 comparisons | easy to write | the slowest |
| insertion | about 250,000 | **nearly sorted** lists: almost free | long mixed-up ones |
| merge | about 10,000 | big lists | needs extra memory |

::: What would you take?
? a) 2 million animals b) one new tag comes into a sorted list c) an exam question with 5 numbers "using a bubble sort"
= a) merge b) insertion c) bubble, and show **every** swap
:::

## Is sorting worth it for one search?

::: One look for one animal in 1,000
? Sort first (10,000), then binary (10)? Or linear (500 on average)?
= linear. But if you search 1,000 times a day, sorting once pays off by the 21st search
:::

## Mustering

Write 12 numbers on sheets and hand them out. A drover (one person) may only say: *compare these two* and *swap*. Do bubble and insertion with a stopwatch and a counter. Then two drovers do merge sort **at the same time**: why's that possible here, and not with bubble sort?
