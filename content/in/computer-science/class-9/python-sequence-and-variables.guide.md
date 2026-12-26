## A steel dabba with a label

Picture a kitchen shelf with steel boxes that carry labels: rice, dal, salt. The label is not the rice. It tells you where to look. In Python the label is the **variable name** and what lies inside is the **value**.

```py
rice = 5
rice = rice + 2
print(rice)
---
7
```

As maths, the second line would be nonsense, for no number equals itself plus two. In Python `=` is an order: work out the right side first, then put the result under the name on the left. Read it as “rice **becomes** rice plus 2”.

## One line after another

A program without decisions and loops runs from top to bottom, each line once. This is called **sequence**. The order decides the result.

```py
a = 3
b = a * 2
a = 10
print(a, b)
---
10 6
```

`b` does not change when `a` changes. It was worked out in line 2 and does not remember where it came from. This surprises many people who know spreadsheets, where a formula stays alive.

::: Keep a table while you read
? What is printed? `p = 4`, `q = 9`, `p = p + q`, `q = p - q`, `print(p, q)`
After line 3: p is 13, q is still 9.
After line 4: q is 13 − 9 = 4.
= 13 4
:::

Such a table, one column for each name and one row for each line, is the most honest tool a programmer has. Do not keep the values in your head.

## Swapping two glasses

Two glasses, one with nimbu pani and one with buttermilk: to change them over you need a third glass.

```py
a = "nimbu pani"
b = "buttermilk"
spare = a
a = b
b = spare
print(a, "|", b)
---
buttermilk | nimbu pani
```

Without `spare`, the line `a = b` would pour one drink away for ever. Python also knows a short way, `a, b = b, a`, which works out the right side completely before it stores anything.

## Sharing sweets: // and %

You have 33 laddoos and boxes for 7.

| Expression | Question | Result |
| 33 / 7 | how much is it exactly? | 4.714285714285714 |
| 33 // 7 | how many boxes are full? | 4 |
| 33 % 7 | how many are left over? | 5 |

The two answers always fit together: 4 × 7 + 5 = 33. Use this as a check.

::: Rupees out of paise
? A shop’s program has the bill as 4750 paise. Which two expressions give the rupees and the paise?
100 paise make one rupee, so ask how many hundreds are full.
4750 // 100 is 47, and 4750 % 100 is 50.
= `bill // 100` and `bill % 100`: ₹47 and 50 paise
:::

A number is even if `n % 2` is 0. The last digit is `n % 10`. A small sign with a great deal of use.

## Who goes first?

Python keeps the order you know from maths: brackets, then powers `**`, then `*` `/` `//` `%`, and last `+` and `-`. Equals go from left to right.

```py
print(7 * 3 + 8)
print(7 + 3 * 8)
print((7 + 3) * 8)
print(2 ** 3 * 2)
---
29
31
80
16
```

When you are in doubt, put brackets. They cost nothing and tell the next reader what you had in mind.

## Four kinds of value

| Type | Example | Watch out |
| int | 47 | whole number, may be negative |
| float | 47.0 | has a point, even if .0 follows |
| str | "47" | text; you cannot calculate with it |
| bool | True | capital T, no quotes |

`input()` always hands you a `str`, even if the person types digits. That is why this common beginning goes wrong:

```py
# input: 12
age = input("Age: ")
print(age * 2)
print(int(age) * 2)
---
1212
24
```

The text was written twice. `int()` turns it into a number.

## Names that are allowed

A name may hold letters, digits and the underscore, and must not begin with a digit. `marks2` is fine; `2marks` is not. A space is not allowed, so write `total_marks`. Python sees capital and small letters as different: `Total` and `total` are two boxes. Words that Python needs for itself, such as `if` and `for`, are taken.

A good name saves a comment. `s = d / t` could be anything, `speed = distance / time` explains itself.

## Errors speak

- `pritn("Hi")` → NameError: name 'pritn’ is not defined. The word is misspelt.
- `print("Hi)` → SyntaxError. A quotation mark is missing.
- `"5" + 3` → TypeError. Text and number cannot be added.

Read the last line of the message first. It names the kind of error, and the line number stands above it.

## Bill for a small stall

Python comes into the CBSE syllabus in Class XI, but a phone with an online interpreter is enough to begin. Write a program with three variables for the price of tea, the number of cups and the note that the customer gives. Print the bill and the change. Then change only the first three lines and run it for the next customer. You have just seen why one uses variables at all.
