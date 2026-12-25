## A letter to the back of the queue

You are standing in a long queue and want to know how many people are in front of you. You cannot see that far. So you ask the one in front: “How many are in front of *you*?” She does not know either, and asks the next. The very first one says: “None.” Now the answer comes back: none, one, two, three… Each adds one and passes it on.

That is **recursion**. Each person solves a slightly *smaller* version of the same problem, until somebody can answer without asking.

In the Leaving Certificate recursion is named among the core ideas, and quicksort is its most famous use.

## Two parts, always

```py
def ahead(position):
  if position == 1:
    return 0
  return 1 + ahead(position - 1)

print(ahead(5))
---
4
```

- The **base case**: here the function gives an answer without calling itself.
- The **recursive step**: it calls itself with something that is *closer to the base case*.

If either of them is missing, the function calls and calls until the memory for calls is full. Python says `RecursionError`.

## Down, and up again

The computer has to remember where each unfinished call was waiting. It puts them on a **stack**.

::: ahead(4)
? What is waiting, and what comes back?
ahead(4) needs 1 + ahead(3)
ahead(3) needs 1 + ahead(2)
ahead(2) needs 1 + ahead(1)
ahead(1) is 0: the base case, the lowest point
back: 1 + 0 = 1, then 1 + 1 = 2, then 1 + 2 = 3
= 3. Four calls were on the stack at the same time.
:::

Write it down like this, one line lower for each call, then upwards. Nobody can keep it in the head.

## Before or after the call?

```py
def one(n):
  if n > 0:
    print(n, end=" ")
    one(n - 1)

def two(n):
  if n > 0:
    two(n - 1)
    print(n, end=" ")

one(4)
print()
two(4)
---
4 3 2 1
1 2 3 4
```

Two identical functions but for the order of two lines. In `one` it prints on the way **down**, in `two` on the way **up**, when the small calls have finished. If an output question confuses you, ask first: is the *print* before the call or after it?

## How to invent one

Do not try to imagine the whole thing. Believe that the function *already works* for the smaller case. Then ask only: how do I make my answer out of that one?

- *Power:* x to the n is x times (x to the n − 1), and x to the 0 is 1.
- *Sum of a list:* first item plus the sum of the rest. The empty list has the sum 0.
- *Turn a word round:* last letter, then the rest turned round.
- *Digits:* the last digit is n % 10, the rest is n // 10.

```py
def turn(word):
  if len(word) <= 1:
    return word
  return word[-1] + turn(word[:-1])

print(turn("Tuam"), turn("a"))
---
mauT a
```

## When it becomes horribly slow

The Fibonacci numbers 1, 1, 2, 3, 5, 8, 13… Each is the sum of the two before. The translation is short and elegant:

```py
calls = 0
def fib(n):
  global calls
  calls = calls + 1
  if n <= 2:
    return 1
  return fib(n - 1) + fib(n - 2)

for n in (10, 20, 25):
  calls = 0
  print(n, fib(n), "calls:", calls)
---
10 55 calls: 109
20 6765 calls: 13529
25 75025 calls: 150049
```

Why so many? fib(25) calls fib(24) and fib(23), but fib(24) calls fib(23) *again*, and so on. The same work is done thousands of times. A loop with two variables needs 23 steps. If you store results that you already have (*memoisation*), recursion too becomes quick.

## Recursion or a loop?

| | Loop | Recursion |
| Memory | little | one place on the stack for each open call |
| Speed | usually a bit quicker | the calls cost something |
| Reads well for | counting, going through a list | trees, folders inside folders, mazes, quicksort |

Anything recursive can also be written with a loop and a stack of your own. The question is what is easier to understand. How would you count the files in a folder that has folders in it that have folders in it? With recursion it is four lines: *count my files, and for each folder ask it the same question.*

## Find the mistake

```text
def down(n):
    if n == 0:
        return "done"
    return down(n - 2)
```

With n = 6 it is fine. With n = 7 it goes 7, 5, 3, 1, −1… and jumps over the zero. A base case with `<=` is safer than one with `==`.

## Check yourself

1. f(1) = 3, and f(n) = f(n − 1) + 4. What is f(4)?
2. def g(n): if n < 10: return 1, else: return 1 + g(n // 10). What does g(5820) give, and what does g do?
3. What is printed by `two(3)` from above?

*Answers: 1. 15. 2. 4. It counts the digits. 3. 1 2 3.*
