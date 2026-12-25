## A word in the dictionary

You look for *pōhutukawa* in a thick dictionary. Nobody starts with page 1. You open it somewhere in the middle, see *k*, and throw the whole front half away. You did not learn that at school. It is called **binary search**, and it is one of the best ideas in computing.

## Linear search: one after the other

!cells 41 12 77 30 58* 9 | Looking for 58: 41 no, 12 no, 77 no, 30 no, 58 yes. Five looks

It is slow, but it always works, even in a mess.

::: Best and worst
? A list has 60 items. How many looks at best, and how many at worst?
= 1 and 60. And 60 too if it is not in there at all. Only then are you sure
:::

## Binary search: always the middle

The list has to be **sorted**.

!cells 3 8 14 21 27 35 42 50 66 noidx

::: Look for 42
/ Places 0 to 8. The middle is (0 + 8) ÷ 2 = 4: there is 27. 42 is bigger, so everything up to 27 goes.
/ Places 5 to 8. The middle is 13 ÷ 2 = 6.5, round **down** to 6: there is 42.
= Found after 2 looks
? And 8?
= 27: too big, take the left. Places 0 to 3, the middle is 1: there is 8. Also 2 looks
? And 30, which is not in there?
= 27, then places 5 to 8: 42, then place 5: 35. Now nothing is left. 3 looks, and you are certain
:::

After each look, **the middle one is thrown away too**. If you leave it in, the search may go round for ever.

## How fast is it?

Each look halves what is left.

| Items | Linear, at worst | Binary, at worst |
| 15 | 15 | 4 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

::: Double it
? The list grows from 1000 to 2000 items. How many more looks does each need?
= Linear up to 1000 more. Binary **one** more
:::

## In Python

```py
def find(items, wanted):
    low = 0
    high = len(items) - 1
    looks = 0
    while low <= high:
        middle = (low + high) // 2
        looks = looks + 1
        if items[middle] == wanted:
            return middle, looks
        if items[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return -1, looks

print(find([3, 8, 14, 21, 27, 35, 42, 50, 66], 42))
print(find([3, 8, 14, 21, 27, 35, 42, 50, 66], 30))
---
(6, 2)
(-1, 3)
```

## When slow is better

::: Which would you use?
? *A lost sock in a full drawer.* / *A name in a sorted list of 4000 members, a hundred times a day.* / *Once, in a mixed-up list of 20.*
= Linear: socks are not sorted. Binary. Linear: sorting first would take longer than looking
:::

## The liar's list

::: What goes wrong?
? The list is 5, 30, 12, 44, 20 and somebody uses binary search for 30.
= The middle is 12. 30 is bigger, so it looks on the right and finds nothing. It says "not there", although it is. It does not notice that the list was not in order
:::

## At home

Play *higher or lower* from 1 to 100. Whoever always takes the middle needs at most 7 guesses. Play it with somebody who guesses by feeling, ten rounds each, and add up the guesses.

## Try it yourself

Take 15 cards with numbers, sorted and face down. Find a number and count. Is there any number for which you need more than 4? Then shuffle, and count again with linear search.
