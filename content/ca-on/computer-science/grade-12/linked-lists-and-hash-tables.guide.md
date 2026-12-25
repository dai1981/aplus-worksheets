## A treasure hunt and a coat check

In a **treasure hunt**, each clue tells you where the next one is. You need only the first clue, but you can’t jump to the seventh. That is a linked list. At a **coat check**, the number on your ticket leads straight to the hook. That is a hash table.

Both answer the same question, *where is my item?*, in opposite ways.

## Linked list: the order is in the arrows

!net S=30,40,Start A=110,40,Ajax B=200,40,Barrie C=300,40,Cobalt S>A A>B B>C 350x80 | The nodes can lie anywhere in memory. Only the arrows make the order.

In memory it looks messy, and that’s fine:

| Address | Data | Next |
| 0 | Cobalt | −1 |
| 1 | Ajax | 3 |
| 2 | (free) | |
| 3 | Barrie | 0 |

Start is 1. Follow the numbers: 1 → 3 → 0 → end. If you read the table from top to bottom, you get the wrong list. **Never read the rows in order. Always follow the pointers.**

## Insert without moving anyone

Put *Brampton* between Barrie and Cobalt, into the free place 2.

| Step | Change |
| 1. fill the new node | place 2: Brampton, next = 0 |
| 2. redirect the one before | Barrie: next = 2 |

Only two entries change, no matter how long the list is. But the order of the steps counts. If you redirect Barrie first without having noted the 0, nobody knows any longer where Cobalt is.

```py
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

cobalt = Node("Cobalt")
barrie = Node("Barrie", cobalt)
start = Node("Ajax", barrie)

barrie.next = Node("Brampton", barrie.next)

n = start
while n is not None:
    print(n.data)
    n = n.next
---
Ajax
Barrie
Brampton
Cobalt
```

To delete a node, make the one before it point to the one after it. The node itself just isn’t visited any more.

## Hash table: calculate the place

The hash function turns the key into an index. A simple one: key % 7.

::: Fill the table
? Store 50, 23, 85 and 64 in 7 places. If a place is taken, use the next free one.
50 % 7 → 1
23 % 7 → 2
85 % 7 → 1, taken. 2 is taken, too. So 3
64 % 7 → 1, taken. 2 and 3 are taken. So 4
= Places 1, 2, 3, 4
:::

!cells ·~ 50 23 85! 64! ·~ ·~ | Orange: these two didn’t get the place that was calculated for them.

Two keys with the same place are a **collision**. It isn’t an error. It happens in every hash table, and a good plan for it is part of the design.

| Plan | How | The price |
| linear probing | go to the next free place, and from the end back to 0 | clusters form, as above |
| chaining | each place holds a little linked list | extra memory for the pointers |

When you **search** for 64 you have to walk the same way: 1, 2, 3, 4. If you meet an empty place first, the key isn’t in the table. That is why you can’t simply empty a place when you delete a key. You’d break the trail for everybody behind it.

## A good hash function

- It gives the **same** result for the same key each time.
- It spreads the keys **evenly**. The first digit of an Ontario phone number would be a poor choice: thousands begin with 416, 705 or 613.
- It’s **quick**.

Programmers like a table size that is a prime number, and they make the table larger when it’s about 70% full.

## The comparison

| | Python list | Linked list | Hash table |
| Go to item 500 | O(1) | O(n) | there’s no “item 500” |
| Find a value | O(n) | O(n) | O(1) on average |
| Insert at the front | O(n) | O(1) | O(1) on average |
| Keeps an order | yes | yes | not by itself |

A Python dictionary is a hash table. That’s why `if name in members` is so much quicker with a dictionary or a set than with a list.

## Act it out

Six students are the nodes. Each holds a card with a town and points to somebody else in the room. The teacher only knows who is first. Now insert a seventh, then remove one. Whoever loses their arrow has shown the class what a *memory leak* is: a node that still exists but that nobody can reach.
