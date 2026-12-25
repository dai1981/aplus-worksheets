## A treasure hunt and a cloakroom

Two old problems: how do you slip something into the middle of a long row without moving all the rest? And how do you find something among a million things without searching?

The first is answered by the **linked list**, the second by the **hash table**. Neither is required for the Leaving Certificate. But you use the second every day: a Python dictionary *is* one.

## The linked list: each knows only the next

In a treasure hunt every note tells you where the next one lies. In a linked list each *node* holds a value and a **pointer**, the address of the next node. It does not matter where they lie in memory.

| Address | Value | Pointer |
| 0 | Clifden | 3 |
| 1 | Sligo | null |
| 2 | Bantry | 0 |
| 3 | Kilrush | 4 |
| 4 | Roundstone | 1 |

*Start = 2.* So go to box 2: Bantry, then 0: Clifden, then 3: Kilrush, 4: Roundstone, 1: Sligo, and null means the end. Alphabetical order, though in memory everything lies about at random.

**Reading it from top to bottom is the classic mistake.** The addresses are only addresses.

::: Put in “Galway”
? It belongs between Clifden and Kilrush.
Write Galway into a free box, say 5.
Galway points to where Clifden pointed: 3.
**Then** Clifden points to 5.
= Two pointers, and nothing has been moved.
:::

The order of the steps is vital. If you change Clifden’s pointer first, nobody knows any longer where Kilrush is, and the rest of the list is lost.

To take out Kilrush, let Clifden (or Galway) point past it, straight to 4.

And the disadvantage? To reach the 500th item you must go through the 499 before it. There is no `list[499]` in one step.

| | Array | Linked list |
| Reach the n-th item | at once | walk there |
| Insert in the middle | move everything | change two pointers |
| Memory | a single block | bits and pieces, plus the pointers |

## The hash table: calculate, do not search

In a theatre cloakroom the coat is hung on the hook with the number on your ticket. Nobody searches. A hash table does the same, only it *works out* the hook from the thing itself.

> hook = key % size

With 7 hooks the key 24 goes to 24 % 7 = 3. To find it again, you calculate again. One step, whether there are ten things or ten million.

## Two coats on one hook

::: Fill a table with 7 places
? Keys in this order: 24, 15, 38, 10, 22, using linear probing
24 % 7 = 3, free: place 3
15 % 7 = 1, free: place 1
38 % 7 = 3, taken: a **collision**. The next one, 4, is free.
10 % 7 = 3, taken. 4 is taken. 5 is free.
22 % 7 = 1, taken. 2 is free.
= 0: –, 1: 15, 2: 22, 3: 24, 4: 38, 5: 10, 6: –
:::

!cells _ 15 22~ 24 38~ 10~ _ | Grey: these had to move on.

After the last place you go back to 0, just like in a circular queue.

To *find* 10 you follow the same path: 3? no. 4? no. 5? yes. If you come to an **empty** place, you know that it is not in the table at all. That is why you cannot simply empty a place when something is deleted, for then the trail would break off there. You leave a marker: *something was here*.

The other way is **chaining**: on every hook hangs a small linked list. And so the two halves of this page meet.

## What makes a good hash function?

- the **same key** always gives the same place,
- it is **quick** to calculate,
- it **spreads** the keys evenly.

If you took the first letter of the surname in an Irish school, O and M would be bursting and Q and X would be empty. Better to use all the letters. And it helps if the size is a prime number: with size 10 all keys that end in 0 would land in the same place.

When the table is more than about two thirds full, collisions pile up. Then a new, larger one is made and everything is hashed again. Python does this for you without a word.

```py
size = 7
table = [None] * size
for key in [24, 15, 38, 10, 22]:
  place = key % size
  while table[place] is not None:
    place = (place + 1) % size
  table[place] = key
print(table)
---
[None, 15, 22, 24, 38, 10, None]
```

What would happen with an eighth key? The *while* would go round for ever. A real program has to check first whether there is room.

## Not the same as for passwords

A password hash must be impossible to turn back, and slow on purpose. A hash for a table should above all be quick. Same word, different job.

## Check yourself

1. In the list above start changes to 0. Which town is no longer reached?
2. Size 11. Where do 47 and 36 go, in this order?
3. Why is an array better if you often need “the 300th item”?

*Answers: 1. Bantry. 2. Both give 3. So 47 goes to 3 and 36 to 4. 3. It can calculate the address at once. A linked list has to walk there.*
