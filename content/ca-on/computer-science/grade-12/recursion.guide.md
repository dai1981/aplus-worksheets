## A line at the box office

You stand in a long line and want to know your place. You can’t see the front. So you ask the person ahead of you: “Which place are you?” They ask the person ahead of *them*, and so on. The first one says “One”. Then the answers come back: two, three, four … and you’re number eleven.

That is recursion. Everybody asks the same question about a **slightly smaller** line, one person knows the answer without asking, and the result grows on the way back.

## Every recursion has three parts

```py
def place(people_ahead):
    if people_ahead == 0:
        return 1
    return place(people_ahead - 1) + 1

print(place(10))
---
11
```

| Part | Here | If it’s missing |
| base case | no one ahead: return 1 | the calls never stop |
| a smaller problem | people_ahead − 1 | the calls never stop, either |
| use the answer | + 1 | you get the base case back, whatever you ask |

## Follow the stack

Trace f(4) with f(n) = n × f(n − 1) and f(0) = 1. Write downwards while the calls open, and upwards while they close.

| Going down | Coming back |
| f(4) waits for f(3) | 4 × 6 = 24 |
| f(3) waits for f(2) | 3 × 2 = 6 |
| f(2) waits for f(1) | 2 × 1 = 2 |
| f(1) waits for f(0) | 1 × 1 = 1 |
| f(0) is the base case | 1 |

Read the right-hand column from the bottom up. Each waiting call keeps its own n on the **call stack**. That costs memory, and Python stops at about 1000 open calls with a RecursionError.

## Before or after? It changes everything

```py
def down(n):
    if n > 0:
        print(n, end=" ")
        down(n - 1)

def up(n):
    if n > 0:
        up(n - 1)
        print(n, end=" ")

down(4)
print()
up(4)
---
4 3 2 1
1 2 3 4
```

What stands *before* the call happens on the way down. What stands *after* it happens on the way back.

## Where recursion is the natural choice

A folder contains files and other folders. How deep does it go? You don’t know, and with recursion you don’t have to.

```py
def size(folder):
    total = 0
    for item in folder:
        if isinstance(item, list):
            total += size(item)
        else:
            total += item
    return total

project = [120, [40, 60, [5, 5]], 300]
print(size(project))
---
530
```

With loops alone you would need to manage a stack yourself. Trees, mazes and the Sierpinski triangle are the same kind of problem: **the whole looks like its parts**.

## When it’s a bad idea

```py
calls = 0
def fib(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(20), "with", calls, "calls")
---
6765 with 21891 calls
```

Nearly 22 000 calls for one number! fib(18) alone is worked out twice, fib(17) three times. Remember each result in a dictionary (**memoization**) and about 40 calls are enough. Or use a loop with two variables.

::: Loop or recursion?
? Add up the numbers from 1 to 100000
There is only one smaller problem each time, no branches
Python would stop near 1000 calls
= A loop
:::

## Write your own: three steps

Don’t try to imagine all the calls at once. Nobody can. Instead:

1. What is the **smallest** case, and what is its answer?
2. Suppose the function already works for a problem that is one size smaller. **Trust it.**
3. What do I still have to do to get from there to the full answer?

Try it with a word: is *kayak* the same backwards? Smallest case: no letter or one letter, yes. Otherwise the first and the last letter have to match, and the middle has to be a palindrome, too. That sentence is already the program.
