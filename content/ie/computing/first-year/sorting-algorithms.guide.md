## Line up by height

Ask your class to line up by height *without* anybody giving orders. There will be a lot of noise, and then somebody invents a rule. Usually it is one of two. Either everyone looks at the person beside them and swaps if needed, or one person at a time walks along the line and steps in where they fit. These rules have names: **bubble sort** and **insertion sort**.

## Bubble sort: only neighbours talk

Compare the first two. If the left one is bigger, swap. Move along by **one** place and do it again.

!cells noidx Start: 6 2 9 4 / swap: 2* 6* 9 4 / leave: 2 6* 9* 4 / swap: 2 6 4* 9* | One pass over four numbers takes three comparisons.

After one pass the biggest number is at the end and will never move again. The rest is *better* but not finished. Here 6 and 4 are still the wrong way round.

Three facts answer most questions:

- A list of n numbers needs **n − 1** comparisons in the first pass.
- After k passes the k biggest numbers are in place.
- If a pass makes **no swap at all**, the list is sorted and you can stop.

## Insertion sort: make a gap

The first number counts as sorted. Take the next one, move everything bigger one step to the right, and put it into the gap. This is how most people sort a hand of cards.

!cells noidx Start: 7* 3 8 5 / 3_goes_in: 3* 7* 8 5 / 8_stays: 3* 7* 8* 5 / 5_goes_in: 3* 5* 7* 8* | The green part is always in order, but not finished: 5 still pushes in between.

If the list is *nearly* in order, insertion sort is very quick, because hardly anything has to move. Think of a shop shelf where one book was put back in the wrong place.

## Merge sort: two tidy piles into one

Merging is the clever part. Both piles are already sorted, so the smallest number can only be **on top of one of them**. Look at the two tops, take the smaller, and look again.

::: Merge [3, 8, 20] and [5, 6, 31]
? What does the result look like?
tops 3 and 5: take 3
tops 8 and 5: take 5
tops 8 and 6: take 6
tops 8 and 31: take 8, then 20
one pile is empty, so the rest follows: 31
= [3, 5, 6, 8, 20, 31]
:::

Merge sort first cuts the list until each piece has one item. A single item is always in order. Then it merges pairs, fours, eights. For a million numbers it needs about 20 rounds, while bubble sort would need up to a million passes.

## Which one, and why?

| | Good at | Weak at |
| Bubble sort | easy to write and to explain | very slow on long lists |
| Insertion sort | short lists, nearly sorted lists | long lists in reverse order |
| Merge sort | long lists | needs space for a second copy |

## A bubble sort you can read

```py
nums = [6, 2, 9, 4]
for p in range(len(nums) - 1):
  for i in range(len(nums) - 1):
    if nums[i] > nums[i + 1]:
      nums[i], nums[i + 1] = nums[i + 1], nums[i]
print(nums)
---
[2, 4, 6, 9]
```

The line with the two commas swaps two values. Many languages need a third variable for that, like a spare plate when you swap the food on two plates. And why `len(nums) - 1` in the inner loop? Because `nums[i + 1]` would run off the end if i reached the last index.

## Mistakes to look out for

- Writing down the *sorted* list when the question asks for **one pass**. Do each comparison and stop at the end of the row.
- Taking the biggest number out in bubble sort and putting it at the end. It has to travel there swap by swap, and on the way the others shift.
- Leaving out equal numbers. If 5 stands there twice, it stands there twice afterwards.

## Check yourself

1. What is [9, 4, 7, 1] after one pass of bubble sort?
2. Insertion sort has [10, 25, 40 | 18, 3]. What comes after the next step?
3. How many comparisons are in the first bubble pass over 12 numbers?

*Answers: 1. [4, 7, 1, 9]. 2. [10, 18, 25, 40, 3]. 3. 11.*
