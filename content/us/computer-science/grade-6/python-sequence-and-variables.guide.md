## From blocks to text

You know "set score to 10" and "change score by 3." In Python it looks like this:

```py
score = 10
score = score + 3
print(score)
---
13
```

Read the second line from **right to left**: take the old score, add 3, and put the result back into score. In mathematics *score = score + 3* would be nonsense. In Python the sign = means "**becomes**."

## Trace with pencil and paper

```py n
a = 5
b = 2
a = a + b
b = a * 3
a = b - 1
print(a, b)
---
20 21
```

| Line | a | b |
| 1 | 5 | |
| 2 | 5 | 2 |
| 3 | 7 | 2 |
| 4 | 7 | 21 |
| 5 | 20 | 21 |

In line 4 the *new* a (7) is used, because line 3 is already over. Each line sees the world as the line before has left it.

::: Will b follow?
? x = 4, y = x, x = 9. What is y?
y got a *copy* of the 4. Nobody has told y about the change.
= 4
:::

## Three ways to divide

```py
print(17 / 5)
print(17 // 5)
print(17 % 5)
---
3.4
3
2
```

- `/` gives a decimal number. Always, even 10 / 5 is 2.0.
- `//` throws away what comes after the point: how many *full* groups?
- `%` is the remainder: how many are left over? (In pseudocode: MOD.)

::: Eggs in boxes
? You have 50 eggs, and 12 fit into a box. How many full boxes, and how many eggs are left over?
`50 // 12` gives 4, because 4 × 12 = 48. `50 % 12` gives 2.
= 4 full boxes and 2 eggs
:::

```py
minutes = 135
h = minutes // 60
m = minutes % 60
print(h, "h", m, "min")
---
2 h 15 min
```

## Order of operations

As in math class: first `( )`, then `**`, then `*  /  //  %`, then `+` and `-`.

```py
print(2 + 3 * 4)
print((2 + 3) * 4)
print(2 ** 3 + 1)
---
14
20
9
```

## What kind of value is it?

| Type | Example | Used for |
| **int** | 7 | counting |
| **float** | 7.0, 0.5 | measuring |
| **str** | "7", "Hi" | text |
| **bool** | True, False | yes or no |

The quotation marks make the difference!

```py
print(7 + 7)
print("7" + "7")
print("ha" * 3)
---
14
77
hahaha
```

With text, + means "glue together."

## Input is always text

```py
# input: 5
age = int(input("Your age? "))
print(age + 1)
---
6
```

(The user typed 5.) Without *int(…)* the program would stop, because Python cannot add 1 to a text.

::: What is printed?
? n = input() and then print(n * 2). The user types 21.
n is the text "21." Text times 2 means twice in a row.
= 2121, and not 42
:::

## Three kinds of errors

- **Syntax error:** Python cannot read the sentence: `print("Hi"`. The program does not even start.
- **Runtime error:** it starts and then crashes: a variable that was never given a value, or a division by 0.
- **Logic error:** it runs, but the result is wrong: + instead of *. The worst kind, because nobody warns you!

::: Which kind?
? (a) `total = total + 1`, but total does not exist yet. (b) The average is calculated as a + b / 2. (c) `prnt("Hi")`
= (a) runtime. (b) logic; it needs ( ). (c) runtime: Python can read it but does not know *prnt*.
:::

## Good names

`t = p * q` works. `total = price * quantity` explains itself. Rules: letters, digits, and _ only; no space; not a digit at the front; *Score* and *score* are two different variables.

**Try it:** write a program that asks for a length in inches and tells you how many feet and inches that are. 65 inches should give 5 feet 5 inches. (Which two of the three division signs do you need?)
