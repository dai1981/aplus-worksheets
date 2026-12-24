## Lost on the long road

On the Stuart Highway there's a marker every 10 km. Somewhere the phone line's broken. The technician can drive from marker to marker and measure at each one. Or he can go to the **middle**: does the signal still get here? If so, the break is further on. If not, it's behind him. Then to the middle of the rest.

- marker by marker: **linear search**
- always the middle: **binary search**

::: 280 markers. How many measurements at worst?
? Halve it: 280, 140, 70, 35, 17, 8, 4, 2, 1
= Linear 280, binary about 9. He'll be home for dinner
:::

## Linear, in Python

```py
def linear(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

print(linear([7, 3, 9, 4], 9))
print(linear([7, 3, 9, 4], 5))
---
2
-1
```

Not there? Then you only know that at the **end**. *-1* is the agreed sign for it, because no place has that number.

::: How many comparisons?
? In the list [7, 3, 9, 4]: a) looking for 7 b) for 4 c) for 5
= a) 1 b) 4 c) 4
:::

## Binary, with three fingers

*low* on the left, *high* on the right, *mid* in between. Look for **38**:

!cells 5 12 19 26* 31 38 44 | Round 1: low 0, high 6, mid 3. 26 is too small, so low becomes 4.

!cells 5~ 12~ 19~ 26~ 31 38* 44 | Round 2: low 4, high 6, mid 5. Found!

::: Now look for 20
? 1: mid 3 → 26 too big, high = 2. 2: mid 1 → 12 too small, low = 2. 3: mid 2 → 19 too small, low = 3.
= low (3) is greater than high (2): there's nothing left. Not in the list, after 3 comparisons
:::

*mid = (low + high) // 2*. With low 4 and high 5 that's 4: it's rounded down.

## The condition everybody forgets

::: Try it with [9, 4, 7, 1, 8], looking for 9
? mid = 2 → 7 is too small, so to the right: 1, 8 ...
= "Not found", although it's right at the front! The list wasn't **sorted**
:::

Half the list is thrown away *because* everything on that side must be smaller. If that isn't true, you throw away the treasure as well.

## Doubling costs one step

| Items | Linear at most | Binary at most |
| 15 | 15 | 4 |
| 1023 | 1023 | 10 |
| 1,048,575 | 1,048,575 | 20 |

::: 2 million instead of 1 million: how many steps more with binary?
= One
:::

## So who needs linear?

For a short list, an unsorted one, or one that changes all the time. Putting it in order costs time as well. You don't sort your pencil case to find one pen.

## Test it on people

Get 15 people to stand in line by height (sorted!). One is thinking of somebody's height. You may only ask *"taller or shorter than him?"* How many questions? Then the same people mixed up. And a puzzle to finish: you've got a dictionary, not numbers. What are *smaller* and *greater* there?
