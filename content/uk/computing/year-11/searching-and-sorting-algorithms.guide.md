## It isn’t about understanding any more, but about writing it down

In Year 8 it was enough to be able to do it. Now you have to **show each step** so that an examiner can give marks. Here are the ways that work.

## Binary search: a table with four columns

`[4, 11, 18, 23, 29, 35, 47, 52, 60, 71]`, looking for **52**

| Step | Range (index) | Middle | What now? |
| 1 | 0–9 | 4 → 29 | 52 is greater: right-hand half |
| 2 | 5–9 | 7 → 52 | found |

::: And for 11?
0–9: 4 → 29, less. 0–3: 1 → 11
= Found, also in the second step
:::

::: Looking for 40
0–9: 29, greater. 5–9: 52, less. 5–6: index 5 → 35, greater. 6–6: 47, less. Range empty.
= Not there, after 4 comparisons
:::

**With an even number** there are two middles. Take the left or the right one, but always the same. Write it down: *"I take the left one."*

::: Describe it in words, 4 marks
= Look at the middle item (1). If it is the one wanted, stop (1). If the one wanted is smaller, throw away the middle item and the right half, if larger the left half (1). Repeat with the rest, until found or nothing is left (1). And right at the beginning: **the list must be sorted**
:::

## Bubble: how much do I have to show?

If it says "show each *pass*", one line for each pass is enough. If it says "each *swap*", one line for each swap.

::: Passes for [9, 4, 7, 1, 6]
Pass 1: 4, 7, 1, 6, 9
Pass 2: 4, 1, 6, 7, 9
Pass 3: 1, 4, 6, 7, 9
Pass 4: no swap
= Sorted after pass 3, but the computer only *knows* it after pass 4
:::

::: How many swaps were there in pass 1?
9–4, 9–7, 9–1, 9–6
= 4
:::

## Insertion: draw a line

::: [9, 4, 7, 1, 6]
9 | 4 7 1 6
4 9 | 7 1 6
4 7 9 | 1 6
1 4 7 9 | 6
1 4 6 7 9 |
= The line moves one to the right each time
:::

## Merge: first all apart, then together

::: [9, 4, 7, 1, 6, 3, 8, 2]
Single: 9 – 4 – 7 – 1 – 6 – 3 – 8 – 2
Pairs: 4 9 – 1 7 – 3 6 – 2 8
Fours: 1 4 7 9 – 2 3 6 8
All: 1 2 3 4 6 7 8 9
= Three rounds for 8 items. For 16 it would be four
:::

**The typical slip:** writing the fours side by side without *really* zipping them together. Always compare only the two at the front.

## Which algorithm is this?

```text
for i = 1 to nums.length - 1
    value = nums[i]
    p = i
    while p > 0 AND nums[p - 1] > value
        nums[p] = nums[p - 1]
        p = p - 1
    endwhile
    nums[p] = value
next i
```

::: What gives it away?
= *value* is taken out, and the bigger ones move up until the gap is right: **insertion**. With bubble sort you would see two *neighbours* being swapped, and a variable such as *swapped*
:::

::: And why `p > 0 AND` first?
= Otherwise it would look at index −1 when it gets to the far left
:::

::: Swap two values: what’s wrong?
```text
a = b
b = a
```
= The old value of *a* is lost at once. You need a third box: `temp = a`, `a = b`, `b = temp`
:::

## Compare: always two points and a reason

| | Good | Not so good |
| linear | needs no order; simple | slow with long lists |
| binary | very fast | must be sorted |
| bubble | short to write; notices when it is finished | slow |
| insertion | good if nearly sorted; needs no more memory | slow with long lists |
| merge | fast even with huge lists, always the same time | needs more memory |

::: Justify
? A till keeps a list of the day’s sales, sorted. Every new sale should go into the right place. Which sort?
= Insertion: the list is already sorted except for *one*, so that this one only has to be moved along to its place
:::

::: Measured
? Bubble sort takes 2 s for 5,000 items. How long roughly for 10,000? For 50,000?
Twice as many: 2 × 2 = 4 times as long. Ten times as many: 100 times.
= About 8 s and about 200 s
:::
