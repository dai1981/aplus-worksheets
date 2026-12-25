## Sorting the kūmara

At the packhouse the kūmara come out of the soil in any order. In the shop they lie by size. Somebody has sorted them, and there are clever ways and long-winded ways to do it. The computer has one more problem: it can only ever compare **two** at once.

## Bubble sort: neighbours

Compare two neighbours. If the left one is bigger, swap. Then one step along.

!cells Start: 6 3 8 2 5 / Step_1: 3 6 8 2 5 / Step_2: 3 6 8 2 5 / Step_3: 3 6 2 8 5 / Step_4: 3 6 2 5 8* noidx | One pass: the 8 has bubbled to the end

::: The second pass
? Go on from 3, 6, 2, 5, 8. What does it look like after the next pass?
= 3 and 6 stay. 6 and 2 swap. 6 and 5 swap: 3, 2, 5, 6, 8
? And after the third?
= 2, 3, 5, 6, 8. Done. But the algorithm does one more pass without a swap, because only then does it **know**
:::

After one pass the list is *not* sorted. Only the biggest is certain to be in its place.

## Insertion sort: like cards in your hand

You take the next card and push it into the right place among the ones you already hold.

!cells Start: 6* 3 8 2 5 / Take_3: 3* 6* 8 2 5 / Take_8: 3* 6* 8* 2 5 / Take_2: 2* 3* 6* 8* 5 / Take_5: 2* 3* 5* 6* 8* noidx | Green is already in order

::: How do you tell them apart?
? A list in the middle of sorting is: 4, 9, 11, 2, 7. Bubble or insertion?
= Insertion: the front is in order and the rest has not been touched. With bubble sort the biggest would be at the **end**
:::

## Merge sort: divide the work

Cut the list in half until each piece has only one number. One number is always sorted! Then join the pieces, two and two.

::: The zip
? Join 3, 6, 9 and 2, 7, 8.
/ Look only at the two at the front. Take the smaller.
= 2, then 3, then 6, then 7, then 8, then 9
:::

Whoever just hangs one list behind the other gets 3, 6, 9, 2, 7, 8. Nothing has been sorted there.

## Counting

For 5 numbers, bubble sort compares 4 + 3 + 2 + 1 = 10 times.

| Numbers | Bubble, about | Merge, about |
| 10 | 45 | 34 |
| 100 | 5000 | 700 |
| 1000 | 500 000 | 10 000 |

::: Ten times as many
? The list gets ten times as long. How much more work is there for bubble sort?
= About a hundred times as much. For merge sort only a bit more than ten times
:::

So why does anybody learn bubble sort? Because you can explain it in a minute, and because for ten numbers it does not matter.

## In Python

```py
nums = [6, 3, 8, 2, 5]
swapped = True
passes = 0
while swapped:
    swapped = False
    passes = passes + 1
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            nums[i], nums[i + 1] = nums[i + 1], nums[i]
            swapped = True
print(nums, passes)
---
[2, 3, 5, 6, 8] 4
```

::: Why len(nums) − 1?
? What happens if you leave out the − 1?
= At the last number, i + 1 is outside the list: *IndexError*
:::

## At home

Sort a pack of cards three ways and take the time: bubble, insertion, merge (with two helpers who sort a quarter each and then zip). With helpers, merge sort gets better still. In the other two, a helper is mostly in the way.

## Try it yourself

1. Do bubble sort on 5, 4, 3, 2, 1 and count the swaps. (10, the worst case.)
2. Now 1, 2, 3, 4, 5. What does the *swapped* trick save?
3. Whole classes can do it: line up by birthday, only talking to a neighbour.
