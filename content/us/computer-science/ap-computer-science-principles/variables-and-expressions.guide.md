## The arrow is not an equals sign

`x ← x + 1` would be nonsense in math. Here it is an order in two steps:

1. Work out the **right** side with the *old* values.
2. Store the result in the variable on the **left**.

::: Three short lines
? x ← 2, x ← x + 8, x ← x − 3
2, then 10, then 7
= 7. The blank questions are done backward: 7 + 3 = 10, and 10 − 2 = 8.
:::

## A copy, not a wire

```csp
a ← 5
b ← a
a ← 9
DISPLAY(a)
DISPLAY(b)
---
9 5
```

b received the *value* 5. After that it has no more to do with a. The same is true for y ← x + 3: if x changes later, y stays as it is.

::: Swap them
? What does this do? a ← b, b ← a (start: a = 1, b = 2)
a = 2, b = 2. The 1 is lost.
= Both are 2. You need a third variable: temp ← a, a ← b, b ← temp.
:::

```csp
a ← 1
b ← 2
temp ← a
a ← b
b ← temp
DISPLAY(a)
DISPLAY(b)
---
2 1
```

This little pattern appears again and again on the exam. Three cups with juice and milk show why: without an empty cup you cannot swap.

## The rules of calculation

| First | ( ) |
| Then | `*`, /, MOD, from left to right |
| At last | + −, from left to right |

::: MOD in the middle
? `20 - 17 MOD 5 * 2`
17 MOD 5 = 2, then 2 × 2 = 4, then 20 − 4
= 16
:::

## MOD: what remains

a MOD b is what remains when you take away as many whole b's as possible. For a ≥ 0 it is always one of 0, 1, …, b − 1.

::: Quick examples
? 13 MOD 3, 8 MOD 10, 45 MOD 9, 7 MOD 1
12 fits, 1 remains. 10 does not fit into 8 at all: 8 remains.
= 1, 8, 0, 0
:::

**What is it good for?**

| Question | Expression |
| Is n even? | `n MOD 2 = 0` |
| Is n divisible by 7? | `n MOD 7 = 0` |
| last digit | `n MOD 10` |
| minutes left over | `total MOD 60` |
| going around in a circle | `(day + 1) MOD 7` |

::: Fill the blank
? DISPLAY(total MOD 9) shows 6. Which of the numbers 30, 33, 36, 39 can total be?
30 − 27 = 3, 33 − 27 = 6 ✓, 36 → 0, 39 − 36 = 3
= 33. (24, 15, and 6 would work as well.)
:::

::: Minutes to hours and minutes
? total ← 200. How do you get 3 h 20 min?
minutes ← total MOD 60 → 20
hours ← (total − minutes) / 60 → 180 / 60, that is 3
= The reference sheet has no "integer division." So first take away the remainder, then divide.
:::

```csp
total ← 200
minutes ← total MOD 60
hours ← (total - minutes) / 60
DISPLAY(hours)
DISPLAY(minutes)
---
3 20
```

## Strings

A string is an ordered row of characters. `"7"` is not the number 7. Joining strings is called **concatenation**, and a part of one is a **substring**. If the exam needs such operations, it explains them in the question. Read this explanation carefully; the names are often new, the idea never is.

## Good names, one meaning

`x ← 12` or `ticketsLeft ← 12`? The computer does not care, but the reader does. Each variable gets *one* meaning, and the name says which one. (In the Create task you are asked about it!)

::: Which type fits?
? (a) number of players (b) price (c) phone number (d) game over?
= (a) number (b) number (c) *string*: nobody calculates with it, and the 0 at the front would get lost (d) Boolean
:::

## Tracing with a table

```csp
x ← 3
y ← x * 2
x ← y - x
y ← x + y MOD 4
DISPLAY(x)
DISPLAY(y)
---
3 5
```

| Line | x | y |
| 1 | 3 | |
| 2 | 3 | 6 |
| 3 | 3 | 6 |
| 4 | 3 | 5 |

Line 4: first 6 MOD 4 = 2, then 3 + 2. If you calculate `(3 + 6) MOD 4`, you get 1 and have fallen into the trap.

**Challenge:** swap two *numbers* a and b without a third variable, only with + and −. Test it with 5 and 9. *(a ← a + b, b ← a − b, a ← a − b. Do you see why it works?)*
