## The tailor’s order slip

A tailor in Meerut has a slip for every kurta: *length, collar, colour*. If you leave the collar empty, he sews the usual one. If you write “colour = blue” beside it, he will find it even when it is in the wrong line. Function parameters in Python follow just these rules.

There are three families of functions: **built-in** (`len`), those **defined in modules** (`math.sqrt`) and **user-defined** ones, with `def`.

## Parameter and argument

**Parameters** are the blanks on the slip, in the `def` line. **Arguments** are what the customer fills in, in the call.

```py
def kurta(length, collar="round",
          colour="white"):
    print(length, collar, colour)
kurta(40)
kurta(42, "Nehru")
kurta(38, colour="blue")
kurta(collar="flat", length=44)
---
40 round white
42 Nehru white
38 round blue
44 flat white
```

| Kind | How it is matched |
| positional | by the order |
| keyword | by the name |
| default | the value from the `def` line, if nothing is given |

Two rules follow from the slip. In the `def` line, defaults stand **behind** the parameters without one. In the call, positional arguments stand **before** the named ones.

::: Which headers and calls are legal?
? (a) `def f(a=1, b):` (b) `def g(a, b=2):` (c) `g(b=5, 3)` (d) `g(3, a=4)`
(a) A default before a parameter without one. (c) A position after a name.
(d) a would get two values, 3 and 4.
= only (b); (a) and (c) are syntax errors, (d) is a TypeError
:::

## What comes back

`return` ends the function and hands over a value. Without it the caller gets `None`. Several values, separated by commas, travel as **one tuple**.

```py
def minmax(L):
    return min(L), max(L)
t = minmax([7, 3, 9])
lo, hi = minmax([7, 3, 9])
print(t, hi - lo)
---
(3, 9) 6
```

A function that prints but does not return is called a void function. `x = print("hi")` puts None into x.

## Local and global: two rooms

```py
x = 10
def a():
    x = 5
    print(x, end=" ")
def b():
    global x
    x += 1
    print(x, end=" ")
a()
b()
a()
print(x)
---
5 11 5 11
```

In `a` the assignment makes a new x that lives only as long as the call. In `b`, `global x` says: I mean the one outside.

Merely **reading** a global variable is allowed without the word. **Assigning** is the point at which Python decides: it is local, unless `global` is written.

::: The surprising error
? `x = 10`, `def c(): print(x); x = 3`. What happens on calling c()?
There is an assignment to x in c, so x is local in the *whole* function.
At the time of the print it has no value yet.
= UnboundLocalError, although a global x exists
:::

The **lifetime** of a local variable is the call. With the next call it starts anew.

## Does the function change my list?

```py
def add(L, n):
    L.append(n)
    n = 0
A = [1, 2]
k = 7
add(A, k)
print(A, k)
---
[1, 2, 7] 7
```

The function gets the same list, not a copy. If it **changes** it (`append`, `L[0] = …`), the caller sees it. If it puts a new thing under the name (`L = []`, `n = 0`), the caller notices nothing. Numbers, strings and tuples can only be replaced, never changed; they are always safe.

::: Follow the label
? `def h(P): P[0] = 9; P = [0, 0]; P[1] = 5`, called with `Q = [1, 2]`. What is Q afterwards?
P[0] = 9 changes the common list: Q is [9, 2].
P = [0, 0] hangs the label P on a new list. From now on Q is left in peace.
= [9, 2]
:::

## Reading an output question in four steps

1. Skip all `def` blocks. Look for the first line that really runs.
2. For every call draw a small box with the parameters and their values.
3. When a `return` comes, cross out the box and write the value in the place of the call.
4. Keep a separate column for global variables.

::: Four steps in use
? `def f(n): return n * 3 - 1` and `print(f(f(2)) + f(1))`
Inside: f(2) = 5. Then f(5) = 14. f(1) = 2.
14 + 2
= 16
:::

## Mistakes that cost marks

- “A default value may stand anywhere.” Only at the end of the parameters.
- “A function must have a return.” It need not.
- “global makes a function quicker.” It only widens its reach, and too much of it makes programs unclear.
- Forgetting the brackets: `f` is the function itself, `f()` is the call.

## Your own toolbox

Look through your report file. Which lines have you written three times or more? Asking for a number between two limits, drawing a line, finding the largest? Turn them into functions with sensible defaults and save them as `my_tools.py`. In the next program write `from my_tools import ask_number`. From this moment you are not only a user of modules, you are the author of one.
