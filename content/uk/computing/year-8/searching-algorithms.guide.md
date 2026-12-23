## Guess my number

I am thinking of a number from 1 to 100. After every guess I say *higher* or *lower*. If you begin with 1, 2, 3 …, it can last 100 goes. If you say **50**, then half of them have gone at a stroke, whatever I answer.

::: How many guesses are always enough?
100 → 50 → 25 → 12 → 6 → 3 → 1
= 7
:::

That is a **binary search**. (The name has to do with *two* halves, not with binary numbers.)

## Linear search: honest, patient, always possible

```py
def linear(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

print(linear([7, 2, 9, 4], 9))
print(linear([7, 2, 9, 4], 5))
---
2
-1
```

::: How many comparisons?
? In a list of 200: a) at best b) at worst c) on average, if it is there
= a) 1 b) 200 c) about 100
:::

## Binary search with three fingers

Left index finger on the beginning (**low**), right one on the end (**high**), nose on the middle (**mid**).

!cells 3 8 12 17 21* 26 30 34 41 | low = 0, high = 8, mid = 4

::: We are looking for 30
low 0, high 8: mid = 4, there is 21. Too small → low = 5
low 5, high 8: (5 + 8) // 2 gives 6, and there is 30
= Found at index 6 after 2 comparisons. Linear would have needed 7
:::

::: And something that isn’t there: 10
0–8: mid 4 is 21, too big → high = 3
0–3: mid 1 is 8, too small → low = 2
2–3: mid 2 is 12, too big → high = 1
Now low is greater than high.
= Not in the list. The fingers have crossed: that’s how the algorithm knows that it is finished
:::

**Two beginner’s mistakes:** not moving *mid* itself out (it has to be mid + 1 or mid − 1, or you may go round in circles), and forgetting to work out the middle anew.

```py
def binary(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

birds = ["avocet", "dunlin", "gannet", "kittiwake", "puffin", "razorbill"]
print(binary(birds, "puffin"))
---
4
```

It works with words as well, as long as they are in alphabetical order.

## How big is the difference?

| Items | Linear, at worst | Binary, at worst |
| 10 | 10 | 4 |
| 1,000 | 1,000 | 10 |
| 1,000,000 | 1,000,000 | 20 |
| 60 million (everyone in England, about) | 60 million | 26 |

Twice as many items: with linear search twice as much work. With binary search **one** comparison more.

::: Why 10 for a thousand?
2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = 1,024
= Ten halvings bring 1,024 down to 1
:::

## So is binary always better?

No. It needs the list to be **sorted**, and sorting costs time.

::: Which one do you take?
? a) Once only, in an unsorted pile of 300 forms. b) A thousand times a day in a list of all library members. c) A list with 5 entries.
= a) linear: sorting would take longer than looking b) sort once, then binary c) linear: simple, and quick enough
:::

::: Would this work?
? Someone uses binary search on [9, 3, 14, 6, 11] to find 9.
mid = 2: 14, too big → high = 1. mid = 0: 9
= Found, by luck. For 11 it goes: 14 too big → looks on the left, and says "not there". Luck is not an algorithm!
:::

## A bug that slept for years

`mid = (low + high) // 2` looks harmless. In many languages, though, a number has a fixed amount of room. If low and high are both more than a thousand million, the sum overflows and turns negative. This mistake lay for about nine years in the standard library of Java before anyone noticed, in 2006. In Python it can’t happen, but it is a lovely example: even an algorithm of eight lines may have a hole in it.
