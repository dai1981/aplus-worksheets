## Linear search: one after the other

You look for a jacket in a pile. There is no order, so you pick up one after the other. That is a **linear search**.

```py
nums = [31, 57, 8, 53, 50]
target = 53
pos = -1
for i in range(len(nums)):
    if nums[i] == target:
        pos = i
        break
print(pos)
---
3
```

- *Best case:* it is the first. 1 comparison.
- *Worst case:* it is last or not there at all. **n** comparisons.
- *Not found* must be an answer, too: here −1.

::: Count the checks
? How many items are checked to find 53?
31, 57, 8, 53: stop.
= 4. (The index is 3, but the number of checks is 4!)
:::

## Binary search: halve it

In a dictionary you do not begin with *aardvark*. You open it in the middle and see whether you must go left or right. This works only because the words are **sorted**.

We look for **40**:

!cells 4 9 15 22! 31 40 52 / 4~ 9~ 15~ 22~ 31 40! 52 | Orange is the middle item. After the first comparison the gray half is gone.

| Step | low | high | middle | value | what next? |
| 1 | 0 | 6 | 3 | 22 | 22 < 40, so right: low = 4 |
| 2 | 4 | 6 | 5 | 40 | found! |

The recipe:

1. middle = `(low + high) // 2`
2. Is it the target? Done.
3. Too small? low = middle **+ 1**. Too large? high = middle **− 1**.
4. If low > high, it is not in the list.

Why + 1? The middle has been checked. If you kept it, the search might go round in circles forever.

```py
nums = [4, 9, 15, 22, 31, 40, 52]
target = 9
low, high, checks = 0, len(nums) - 1, 0
while low <= high:
    mid = (low + high) // 2
    checks += 1
    if nums[mid] == target:
        break
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(mid, checks)
---
1 2
```

::: Something that is not there
? Search for 30 in the same list. Which values are compared?
22 (go right: 4 to 6), 40 (go left: 4 to 4), 31 (go left: high = 3). Now low = 4 > high = 3.
= 22, 40, 31. After 3 checks we know for sure: it is not there.
:::

::: An even number of items
? [21, 32, 44, 48, 49, 59, 77, 79], indexes 0 to 7. Which one is first?
`(0 + 7) // 2` gives 3, because // cuts off the half.
= index 3: the value 48
:::

## How much faster?

With each comparison half of the items drop out.

| Items | Linear (worst) | Binary (worst) |
| 8 | 8 | 4 |
| 100 | 100 | 7 |
| 1,000 | 1,000 | 10 |
| 1,000,000 | 1,000,000 | 20 |

*How do you get 7 for 100?* 100 → 50 → 25 → 12 → 6 → 3 → 1: count the numbers. Or ask: how often must I double 1 to get past 100? 2^7 = 128, so 7 times.

::: Twice as many
? The list grows from 1,000 to 2,000 items. How many more checks at worst?
Linear: 1,000 more. Binary: one more halving.
= For binary search it is only **one** more.
:::

## Then why does anybody still use linear search?

- The list is **not sorted**. Sorting takes much longer than one single search.
- The list is short. For 10 items nobody notices a difference.
- Linear search also finds things like "the first one that is larger than 50 and even."

::: What would you choose?
? (a) 40 coats in a pile, one search. (b) A phone book with 2 million names, thousands of searches a day. (c) A sorted list with 6 items.
= (a) linear; (b) sort it once, then binary; (c) it does not matter
:::

## Do not trust a result on an unsorted list

Binary search for 5 in [7, 2, 9, 5, 1]: the middle is 9, so 5 must be to the *left*: 7, 2 … not found. But 5 is there! The program does not crash. It just gives a **wrong answer**. That is the dangerous part.

**Guess my number:** let a friend think of a number from 1 to 500. What is your first question? How many questions do you need at most? (Answer: 9, since 2^9 = 512.)
