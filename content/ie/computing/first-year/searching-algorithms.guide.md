## Finding a page in a phone book

Before phones had contacts, every house had a thick book of names in alphabetical order. Nobody read it from page 1. You opened it near the middle, saw that you had gone too far, and never looked at the right-hand half again. That was binary search, done by people who had never heard of it.

A pile of unsorted letters is different. There you can only pick up one after the other. That is linear search.

| | Linear search | Binary search |
| How it moves | one item after the other | to the middle of what is left |
| The list must be sorted | no | **yes** |
| 1,000 items, worst case | 1,000 checks | 10 checks |
| Good for | short or unsorted lists | long sorted lists |

## Binary search with your finger

Take the sorted list below and look for **58**.

!cells 9 14 23 37* 41 58 66 / 9~ 14~ 23~ 37~ 41 58* 66 | First the middle, 37. It is too small, so the left part goes. The middle of what is left is 58.

Keep three numbers on paper: `low`, `high` and `middle`.

::: Looking for 58 in 7 items
? How many items are checked?
low = 0, high = 6, middle = (0 + 6) ÷ 2 = 3, and item 3 is 37
58 is larger, so low becomes 3 + 1 = 4
low = 4, high = 6, middle = (4 + 6) ÷ 2 = 5, and item 5 is 58
= Two checks.
:::

If low + high is odd, there are two items in the middle. The questions on this page use `(low + high) // 2`, which always takes the **left** one: half of 0 + 9, rounded down, is 4. Books that round up are not wrong. You only have to stay with one rule all the way through.

And when the item is not there? Then `low` and `high` cross over. Once low is greater than high, there is nothing left to look at, and the answer is “not found”.

## Why halving is so strong

Each check throws away half. Start with 1,000 and count how often you can halve:

1,000 → 500 → 250 → 125 → 62 → 31 → 15 → 7 → 3 → 1

Ten numbers, so ten checks at most. Now double the list to 2,000. Linear search may need 1,000 checks more. Binary search needs **one** more.

!graph 200 1000 linear:1000 binary:10 | Worst case for 1,000 items. The second bar is so low that you hardly see it.

## Is binary search always better?

No, and saying why is worth more than the word “faster”.

- The list has to be **sorted** first, and sorting takes time. For one single search it is not worth it. For a list that is searched all day, it is.
- In a list of five items nobody notices the difference.
- Linear search can be lucky. If the item is first, it needs one check, and binary search needs more.

## In Python

```py
def find(items, target):
  for i in range(len(items)):
    if items[i] == target:
      return i
  return -1

print(find([31, 8, 45, 17], 45))
print(find([31, 8, 45, 17], 99))
---
2
-1
```

This is linear search. The `return -1` stands at the left, **after** the loop. If you indent it into the loop, the function gives up after looking at one item. That is the classic bug here.

## Try it with cards

Lay out 15 playing cards in order, face down. A friend names a card, and you may turn over four. With the middle card each time, four are always enough, because 15 → 7 → 3 → 1. Then shuffle them and try again. It is the best way to feel why “sorted” is not a detail.

## Check yourself

1. Binary search in [5, 12, 18, 26, 33, 47, 59, 71]. Which item is checked first, with the left middle item?
2. Linear search for 9 in [4, 7, 9, 2, 9]. After how many checks does it stop?
3. How many checks can binary search need for 60 items?

*Answers: 1. 26. Half of 0 + 7, rounded down, is index 3. 2. After 3, at the first 9. 3. Six: 60, 30, 15, 7, 3, 1.*
