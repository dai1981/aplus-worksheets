## Plates and passengers

Look at a pile of plates in a canteen. You take the top one, and the clean ones are put on top as well. The plate at the bottom may lie there for months. Now look at the bus stop. Whoever came first gets on first, at least in theory.

These two pictures are the two most important structures in this unit. **Stack:** last in, first out (LIFO). **Queue:** first in, first out (FIFO).

## The stack

| Operation | Does |
| push(x) | puts x on top |
| pop() | takes the top one off and gives it to you |
| peek() | looks at the top one, takes nothing away |
| is_empty() | is there anything? |

Popping from an empty stack is an error, *underflow*. Pushing on to a full one is *overflow*.

::: Follow it
? push(L), push(M), pop(), push(N), push(P), pop(), peek()
L
L M
L (M came out)
L N
L N P
L N (P came out)
= peek gives N, and L N remains.
:::

Write the content after *each* step, with the top always on the same side. Whoever tries to do it in the head loses one somewhere.

**Where do you meet stacks?** The *back* button of the browser. *Undo* in every editor. And, unseen, in every function call: the computer puts down where it has to go on, and picks it up when the function returns.

## A stack that checks brackets

```py
def brackets_ok(text):
  pairs = {")": "(", "]": "["}
  stack = []
  for c in text:
    if c in "([":
      stack.append(c)
    elif c in ")]":
      if stack == [] or stack.pop() != pairs[c]:
        return False
  return stack == []

print(brackets_ok("a[f(2)]"), brackets_ok("a[f(2])"), brackets_ok("((1)"))
---
True False False
```

The bracket opened *last* must be closed *first*. That is LIFO, and so a stack fits perfectly. Every compiler does this with your code.

## The queue

**enqueue** adds at the rear, **dequeue** takes from the front. You find queues at the printer, in the buffer of the keyboard, and with the packets in a router.

If you store it in an array, there is a problem. After a few dequeues there are empty places at the front that nobody uses.

## The circular queue

The trick: after the last place comes the first again. Two numbers point to *front* and *rear*, and each moves on with

> next = (position + 1) % size

!cells 5~ _ _ 8* 3* 9* | Size 6. Front is at index 3, rear at index 5. Where does the next one go?

(5 + 1) % 6 is 0. The place with index 0 still holds an old 5 that has long been served. It is simply written over.

How many are in it? With front 4 and rear 1 in a queue of size 6 the places 4, 5, 0, 1 are used: four. As a formula: (rear − front + size) % size, plus 1. Here 1 − 4 + 6 is 3, and with 1 more it is 4.

## Which structure for what?

| Structure | Length | Can it be changed? | Good for |
| array | fixed | yes | many values of one type, quick to reach |
| list | grows | yes | everyday work in Python |
| tuple | fixed | **no** | things that belong together, such as coordinates (52.7, −9.5) |
| record, dictionary | by name | yes | one person, one product |
| stack | grows and shrinks at one end | only at the top | going back |
| queue | in at the rear, out at the front | only at the ends | waiting in fairness |

**Static** means that the size is fixed beforehand. The memory is reserved, even if it is not used. **Dynamic** structures take what they need, and pay for it with some management.

The Leaving Certificate lists arrays, strings and dates among the data types you have to know. Stacks and queues are not named there. But as soon as you simulate anything, such as people at a post office counter for the *modelling* task, you need a queue.

## In Python

```py
from collections import deque
line = deque()
for name in ["Tomás", "Bríd", "Kofi"]:
  line.append(name)
print(line.popleft(), "is served,", len(line), "are waiting")
---
Tomás is served, 2 are waiting
```

You could also write `mylist.pop(0)`. That works, but then all the others have to move up one place. With a hundred thousand in the list you will notice it. For a stack an ordinary list with `append` and `pop()` is perfect.

## A puzzle

You have only two stacks. Can you build a queue from them? (Push everything on to the first. If somebody is to be served, tip the whole first stack over into the second. Now the oldest lies on top.)

## Check yourself

1. push(4), push(7), push(1), pop(), pop(), push(9). What is in the stack from bottom to top?
2. In a circular queue with 8 places the rear is at 7. Where does the next item go?
3. Undo in a drawing program: stack or queue?

*Answers: 1. 4, 9. 2. To index 0, if it is free. 3. A stack.*
