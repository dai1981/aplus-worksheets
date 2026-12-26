## What is on the workbench

A goldsmith has pliers, wire, a flame and stones. Before he makes an earring, he learns to tell them apart. This page is about the smallest pieces of Python, and the examiners like them because one word decides whether the answer is right.

## Tokens: five kinds of pieces

Take the line `area = 3.14 * r ** 2`.

| Token | In this line | Remember |
| keyword | none | fixed meaning: if, for, True, None, and |
| identifier | area, r | a name that you give |
| literal | 3.14, 2 | a value that is written down |
| operator | `=` `*` `**` | does something |
| punctuator | none | brackets, commas, colon |

**Rules for identifiers**: letters, digits and underscore; no digit in front; no keyword; capitals count.

::: Which ones are allowed?
? `Total_1`, `1_total`, `_total`, `total-1`, `class`, `Class`
1_total begins with a digit. total-1 is a subtraction.
class is a keyword; Class with a capital is not.
= Total_1, _total and Class
:::

## l-value and r-value

In `x = y + 5` the left side must be something that can *receive* a value: a name or a place in a list. That is an **l-value**. The right side only has to *deliver* one: an **r-value**. So `y + 5 = x` is a syntax error.

## Data types in a family tree

- **Numbers**: `int`, `float`, `complex` (such as `3 + 4j`), and `bool` as a special case of int
- **Sequences**: `str`, `list`, `tuple`
- **Mapping**: `dict`
- **None**: the value for “nothing here”

The more important division is another one. **Mutable** objects can be changed on the spot: list, dict. **Immutable** ones cannot: int, float, complex, bool, str, tuple.

```py
a = 10
before = id(a)
a = a + 1
print(id(a) == before)
L = [1, 2]
before = id(L)
L.append(3)
print(id(L) == before)
---
False
True
```

The number was not changed. The label `a` was hung on another object. The list, however, is still the same.

## Operators: who gets the first turn?

| Turn | Operators | Watch out |
| 1 | `**` | from right to left |
| 2 | `-x` | the sign |
| 3 | `*` `/` `//` `%` | left to right |
| 4 | `+` `-` | left to right |
| 5 | `<` `==` `in` `is` … | give True or False |
| 6 | `not`, then `and`, then `or` | in this order |

```py
print(2 ** 3 ** 2)
print(-3 ** 2)
print(17 // 5, -17 // 5)
print(17 % 5, -17 % 5)
print(10 / 5)
---
512
-9
3 -4
2 3
2.0
```

Four surprises in five lines. Powers are worked out from the right: 3² is 9, and 2⁹ is 512. The minus comes after the power. `//` goes **down** to the next whole number, and −3.4 goes down to −4. And `/` always gives a float.

::: Step by step
? What is `5 + 3 * 2 ** 2 // 5 - 1`?
The power first: 4. Then from left to right: 3 × 4 = 12, and `12 // 5` is 2.
5 + 2 − 1.
= 6
:::

**Augmented assignment**: `x += 3` means `x = x + 3`. `x *= 2 + 1` means `x = x * (2 + 1)`, with brackets.

## is, == and in

`==` asks: do they have the same value? `is` asks: is it the same object?

```py
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)
print("ran" in "Gurankumar", 5 not in a)
---
True False True
True True
```

Two people can have the same name; they are not the same person.

`and` and `or` stop as soon as the answer is certain. `n != 0 and 10 / n > 2` is therefore safe even with n = 0. The division is not reached. This is called **short-circuit** evaluation.

## Changing the type

**Implicit**: in 5 + 2.0 Python turns the 5 into 5.0 by itself. **Explicit**: you write `int("42")`. The first happens only where nothing is lost.

## Three errors

| Kind | Example | Who notices it |
| syntax error | `if x = 5:` | Python, before running |
| run-time error | `10 / 0` | Python, while running |
| logical error | `a + b / 2` for the average | only you |

::: What kind?
? `n = input("n: ")` and then `print(n + 1)`, with 4 typed in.
The grammar is right, so the program starts.
input gives a str, and str + int is not possible.
= a run-time error (TypeError)
:::

## From the problem to the program

The syllabus calls for four steps: **analyse** the problem, write an **algorithm**, **code** it, then **test and debug**. If the problem is large, take it apart first, which is called **decomposition**. A mela has stalls, tickets, electricity and safety, and nobody plans these four in one go.

Comments begin with `#`. Good ones tell *why*, not *what*: `# fare doubles after 10 pm` helps, `# multiply by 2` does not.

## An index card for each surprise

Write ten expressions on cards, with the result on the back, but only such as fooled you yourself: `-17 % 5`, `not 0 or 1`, `"2" * 3`. Mix them with the cards of two friends. Whoever is right keeps the card, and whoever is wrong must explain the rule. The heap that is left over is your revision list.
