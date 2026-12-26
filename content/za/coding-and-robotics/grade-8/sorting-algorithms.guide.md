## Lining up for the class photo

*“Sort yourselves by height!”* Within half a minute it is done, but ask how, and nobody can say. Forty people look and shove at the same time. A computer looks at **two** things at a time. For it we need precise rules.

## Bubble sort: only neighbours

Go from left to right. Compare two neighbours. If the left one is larger: swap. Go on by one.

::: The first pass
? 7, 3, 9, 4
7 and 3: swap → 3, 7, 9, 4. 7 and 9: leave it. 9 and 4: swap → 3, 7, 4, 9.
= 3, 7, 4, 9, with two swaps
:::

After the first pass the **largest** is right at the end, like a bubble that has risen to the surface. After the second the second largest is in its place. When there has been a pass *without* a swap, you are finished.

::: And the second pass?
? 3, 7, 4, 9
3 and 7: leave. 7 and 4: swap. 7 and 9: leave.
= 3, 4, 7, 9: sorted
:::

## Insertion sort: like a hand of cards

On the left there is a sorted part, at first only one card. Take the next card and push it to the left until it fits.

::: Push it in
? 5, 8, 2, 6
8 fits already: 5, 8. Take 2: right to the front: 2, 5, 8. Take 6: between 5 and 8.
= 2, 5, 6, 8
:::

If the list is *almost* sorted, this is very quick: most cards stay where they are.

## Merge sort: two queues become one

Two queues, each sorted already. Look only at the two people in **front** and let the smaller go first. Repeat.

::: Zip them together
? [4, 9, 15] and [6, 7, 20]
4; then 6; then 7; then 9; then 15; then 20
= [4, 6, 7, 9, 15, 20]
:::

To get sorted queues you first split everything up until each piece consists of a single number, and one alone is always sorted. For long lists this is by far the quickest of the three.

## Compare

| | Good | Not so good |
| bubble | easy to understand | very slow for much data |
| insertion | nearly sorted lists | long, jumbled ones |
| merge | long lists | needs extra room |

::: Which one?
? A list of 5 000 results is sorted. Three more come in at the end.
Only three have to be put in their place.
= insertion sort
:::

## The swap that swallows a number

Two cups, tea and coffee. To exchange the contents you need a **third** cup. It is the same with variables:

```py
a = 7
b = 3
c = a
a = b
b = c
print(a, b)
---
3 7
```

If you simply write `a = b` and then `b = a`, both are 3 and the 7 is lost. Python has a short form: `a, b = b, a`.

## Why bother with sorting at all?

Because after it everything goes faster: searching by halves, finding the middle one, seeing the three best. A robot that wants to ignore wild sensor readings sorts them first and takes the one in the middle.

::: What does it help with?
? The times of a race: 14.2, 13.9, 15.0, 13.7. What can you say *at once* after sorting?
= who won, who was last, and what the gaps are
:::

## Sorting to music

Eight people get large number cards and stand in a row. One person is the *conductor* and may only say two words: *“Compare!”* and *“Swap!”* Somebody else counts. Sort the same row first with bubble sort, then with insertion sort. Which needs more comparisons, which more swaps? Then line up *almost* in order and do it again. If you like, do it as a dance: each comparison two beats, each swap four. There really are such videos, and nobody who has danced bubble sort ever forgets it.
