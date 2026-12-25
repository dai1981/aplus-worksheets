## The snow on the driveway and the line at the drive-through

The snow that fell last is on top, and you shovel it first. That’s a **stack**: last in, first out, LIFO. The car that came first to the drive-through is served first. That’s a **queue**: first in, first out, FIFO.

Neither of them lets you reach into the middle. That sounds like a drawback, but it’s the point: if only one end can change, there is only one place for mistakes.

| | Stack | Queue |
| Add | push, on top | enqueue, at the rear |
| Take away | pop, from the top | dequeue, from the front |
| Look without taking | peek | peek |
| Taking from an empty one | underflow | underflow |

## In Python

```py
from collections import deque

undo = []
undo.append("type A")
undo.append("type B")
undo.append("bold")
print(undo.pop())

calls = deque()
calls.append("Rosa")
calls.append("Tim")
calls.append("Yuki")
print(calls.popleft())
print(list(calls))
---
bold
Rosa
['Tim', 'Yuki']
```

Why not simply a list with pop(0) for the queue? Because then every other item has to move one place to the front. With 100 000 people in the line, that hurts. A deque takes from the front in one step.

## A stack that checks brackets

Is `{ [ ( ) ] }` correct? And `( [ ) ]`? Counting isn’t enough: in both there are as many opening as closing brackets. The **last** one opened has to be closed first. That sentence contains the word *last*, so it’s a stack.

```py
def balanced(text):
    pair = {")": "(", "]": "[", "}": "{"}
    s = []
    for c in text:
        if c in "([{":
            s.append(c)
        elif c in pair:
            if not s or s.pop() != pair[c]:
                return False
    return not s

print(balanced("{[()]}"), balanced("([)]"), balanced("(("))
---
True False False
```

Three things can go wrong: a wrong partner, no partner, and something left over at the end. The function needs a line for each.

## The circular queue: a skating oval

A queue in an array has a problem. If you take from the front, the empty places pile up at the start while the rear hits the end. The answer is to bend the array into a ring, like the oval at an arena.

!cells after_5: 71 18 90 24 55 ·~ / 2_leave: ·~ ·~ 90 24 55 ·~ / 2_come: 33* ·~ 90 24 55 62* | Six places. First 62 goes to place 5, then the rear wraps round and 33 goes to place 0.

The whole trick is one line: `rear = (rear + 1) % size`.

::: Where is the rear?
? 8 places, rear at 6. Three items are added.
(6 + 1) % 8 → 7
(7 + 1) % 8 → 0
(0 + 1) % 8 → 1
= At index 1
:::

A keyboard keeps your last few letters in such a ring, so that nothing is lost if the computer is busy for a moment.

## Which structure for which job?

| You need | Take | Because |
| a fixed pair, such as latitude and longitude | tuple | it can’t be changed by accident |
| student number → name | dictionary | finds a key in one step |
| “Have I seen this before?” | set | no duplicates, quick look-up |
| things in order, by position | list | index in one step |
| undo, back button, function calls | stack | the last one first |
| print jobs, support calls | queue | fair: the first one first |

## Two stacks make a queue

Here is a puzzle that is often used in interviews. You have two stacks and nothing else. How can they behave like a queue? Take two piles of cards and try it on your desk. (Push everything on pile A. When somebody wants to take one, turn A over onto B, card by card. What was at the bottom is now on top.) Then ask yourself: does that have to happen each time, or only when B is empty?
