## Two answers to the same question

*Where do I put my data so that I find it again, and can still change it?* The array says: neatly side by side. The **linked list** says: anywhere, but everyone knows their neighbour. The **hash table** says: work it out.

| | Array | Linked list | Hash table |
| get the 500th | O(1) | O(n) | – |
| find a value | O(n), sorted O(log n) | O(n) | O(1) on average |
| insert in the middle | O(n): shift everyone | O(1), once you are there | O(1) on average |
| in order? | if sorted | if inserted that way | no! |

## Linked list with a list of free places

In the exam a linked list often lies in an *array*, with two start pointers: `start` for the data and `nextFree` for the empty places, which are chained together as well.

| Index | Data | Pointer |
| 0 | otter | 3 |
| 1 | badger | 4 |
| 2 | | 5 |
| 3 | stoat | null |
| 4 | hare | 0 |
| 5 | | null |

start = 1, nextFree = 2

::: Read in order
1 badger → 4 hare → 0 otter → 3 stoat
= alphabetical
:::

### Insert "mole"

1. Put the data into the free place: index 2 = mole
2. nextFree moves on: 5
3. Look for the place: hare < mole < otter
4. mole → 0 (what *hare* had pointed to)
5. hare → 2

::: Table afterwards
0 otter 3; 1 badger 4; 2 mole 0; 3 stoat null; 4 hare 2; 5 – null
= start = 1, nextFree = 5
:::

::: Why step 4 *before* step 5?
= If hare is bent round first, nobody knows any longer where otter was
:::

### Delete "badger", the first one

::: What changes?
= start = 4. Index 1 goes back into the free list: its pointer gets the old nextFree (5), and nextFree becomes 1. The word "badger" may stay there: it can’t be reached any more
:::

```py
def show(data, ptr, start):
    p = start
    out = []
    while p != -1:
        out.append(data[p])
        p = ptr[p]
    return out

data = ["otter", "badger", "mole", "stoat", "hare", ""]
ptr = [3, 4, 0, -1, 2, -1]
print(show(data, ptr, 1))
---
['badger', 'hare', 'mole', 'otter', 'stoat']
```

**Doubly linked**: also a pointer *back*. **Circular**: the last one points to the first.

::: Which one for a browser’s history? And for a playlist on repeat?
= doubly linked; circular
:::

## Hash table: from the name to the place

::: A hash function for words
? Add up the places in the alphabet, MOD 11. For *owl*: o = 15, w = 23, l = 12.
15 + 23 + 12 = 50
50 MOD 11 = 6
= Place 6
:::

::: And *low*?
= The same letters, the same sum: 6. A **collision**. This hash function is bad: it ignores the order. Better: multiply by 31 after each letter, then add the next
:::

### Two ways out

- **Open addressing** (linear probing): the next free place, at the end round to 0.
- **Chaining**: at each place there hangs a small linked list.

!draw 440 170 ; r 20 14 54 30 L+K 0 ; r 20 44 54 30 L+K 0 ; r 20 74 54 30 L+K 0 ; r 20 104 54 30 L+K 0 ; r 20 134 54 30 L+K 0 ; t 47 35 "4" 14 ; t 47 65 "5" 14 ; t 47 95 "6" 14 ; t 47 125 "7" 14 ; t 47 155 "8" 14 ; r 130 72 80 34 Y+K 5 ; r 260 72 80 34 Y+K 5 ; t 170 95 "owl" 16 ; t 300 95 "low" 16 ; > 76,89 128,89 K ; > 212,89 258,89 K ; r 130 12 80 34 Y+K 5 ; t 170 35 "ant" 16 ; > 76,29 128,29 K | Chaining. *ant*: 1 + 14 + 20 = 35, 35 MOD 11 = 2 … so is it in the right place?

::: Find the mistake in the picture
= 35 MOD 11 is 2, not 4. *ant* hangs on the wrong hook, and nobody would ever find it there. Always check with the hash function!
:::

::: Fill in: size 7, key MOD 7, linear probing
? Put in 15, 22, 8, 40
15 → 1; 22 → 1, taken → 2; 8 → 1, 2 taken → 3; 40 → 5
= place 1: 15, 2: 22, 3: 8, 5: 40
:::

::: What is this lump at 1, 2, 3 called, and why is it bad?
= **Clustering**: the longer the lump, the more likely the next one lands in it, and it grows further. Skipping by 3 rather than 1 helps
:::

### Load factor

::: How full may it get?
? 75 items in 100 places
75 ÷ 100 = 0.75
= About there one makes a new table, twice as big, and enters *everything* anew (**rehashing**), as MOD 200 gives other places
:::

## Choose!

::: Which structure?
? a) spell checker: is the word in there? b) queue in which people may be put in the middle c) print all customers from A to Z d) 365 daily temperatures
= a) hash table b) linked list c) sorted array or a binary search tree, not a hash table d) array
:::
