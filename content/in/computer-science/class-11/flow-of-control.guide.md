## Three roads from one square

Up to now your programs have walked straight on. **Flow of control** is about the other possibilities: turning off (selection) and going round in a circle (iteration). In Class XI it is the part from which practical tests take their first question. The syllabus even names the exercises: the absolute value, sorting three numbers, divisibility, a pattern, the sum of a series, a factorial. Here are all six, each with the thought behind it.

## 1. The absolute value

```py
n = -14
if n < 0:
    n = -n
print(n)
---
14
```

An `if` without `else` is enough, for a positive number should simply stay as it is. Test it with a negative number, a positive one and 0.

## 2. Three numbers in order

You may be tempted to write six cases. Think instead of three children who line up by height: whenever two neighbours stand wrongly, they change places.

```py
a, b, c = 45, 12, 30
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a
print(a, b, c)
---
12 30 45
```

Three separate `if`s, no `elif`: every comparison has to happen. After the second one the largest stands at the end; the third puts the other two in order.

## 3. Divisible or not

```py
n = 56
if n % 7 == 0 and n % 4 == 0:
    print("by both")
elif n % 7 == 0 or n % 4 == 0:
    print("by one")
else:
    print("by none")
---
by both
```

The strictest question comes first. If you begin with `or`, “by both” is never reached.

## 4. A pattern

```py
for i in range(1, 5):
    print(" " * (4 - i), end="")
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
---
   1 
  1 2 
 1 2 3 
1 2 3 4 
```

Before writing, make a table for the paper: row number i, spaces 4 − i, numbers from 1 to i. The outer loop counts rows, the inner one fills a row, and the empty `print()` ends it. If the table is right, the program writes itself.

## 5. The sum of a series

Find 1 + x + x² + … up to xⁿ.

```py
x, n = 2, 5
total = 0
term = 1
for i in range(n + 1):
    total += term
    term *= x
print(total)
---
63
```

There are n + 1 terms, since the 1 in front is x⁰. The next term is made from the last one; that is quicker than working out `x ** i` anew each time.

If the signs alternate, 1 − x + x² − …, multiply `term` by `-x` instead. One character, a new series.

## 6. The factorial

::: Trace 5!
? `f = 1`, then `for i in range(2, 6): f *= i`. Which values does f take?
i = 2: 2. i = 3: 6. i = 4: 24.
i = 5: 120. 6 is no longer reached.
= 2, 6, 24, 120
:::

f begins with 1. With 0 it would remain 0. And 0! comes out as 1, for then the loop does not run at all, which is just as mathematics wants it.

## while, and the digits of a number

```py
n, s = 3845, 0
while n > 0:
    s += n % 10
    n //= 10
print(s)
---
20
```

| Before the round | n % 10 | s after it |
| 3845 | 5 | 5 |
| 384 | 4 | 9 |
| 38 | 8 | 17 |
| 3 | 3 | 20 |

This little machine returns again and again: count the digits, turn the number round, test for a palindrome or an Armstrong number (153 = 1³ + 5³ + 3³). Note that n is destroyed in the process. If you need it afterwards, copy it first.

## break, continue, and the else of a loop

`break` leaves the innermost loop. `continue` goes to the next round. And Python has something that hardly any other language has: a loop may have an **else**. It runs if the loop came to its natural end, that is without `break`.

```py
n = 91
for d in range(2, n):
    if n % d == 0:
        print(d, "divides", n)
        break
else:
    print(n, "is prime")
---
7 divides 91
```

Look at the margin: the `else` belongs to the `for`, not to the `if`. Move it under the `if`, and the program announces “prime” for every number that does not divide.

::: How many lines?
? `for i in range(1, 4):` and inside `for j in range(1, 6):` with `if j == 3: break` before `print(i, j)`. How many lines are printed?
The inner loop prints j = 1 and j = 2, then breaks.
The outer loop continues: three times.
= 6
:::

## Finding faults like a mechanic

| What you see | Where to look |
| runs for ever | nothing in the while changes the condition |
| one round too few | the end of range |
| result printed many times | print is indented too far |
| right for all but the edge | > instead of >= |

The practical examination gives 60 per cent for logic, 20 for documentation and 20 for quality. A comment above each block and names such as `total` instead of `x1` are therefore a fifth of your marks for very little work.

## Take a number for a walk

Choose any number. If it is even, halve it; if it is odd, triple it and add 1. Repeat until 1 appears. Write this with `while`, count the steps and find the longest walk among the numbers below 100. Nobody on earth has yet proved that 1 is always reached. You will have written a program about an unsolved riddle in ten lines.
