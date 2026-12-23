## Read it from right to left

```py
eggs = 6
eggs = eggs + 6
print(eggs)
---
12
```

In maths *eggs = eggs + 6* would be nonsense. In Python the **=** is an arrow that points to the left. First the right-hand side is worked out (6 + 6). Then the result goes into the box, and the old 6 is gone.

::: Follow it
? What are a and b at the end? *a = 3, b = a, a = 10*
b gets the value 3. When a changes later, b does not notice.
= a is 10, b is 3
:::

## Dividing in three ways

A school orders minibuses. 50 pupils, 16 seats in each.

```py
pupils = 50
print(pupils / 16)
print(pupils // 16)
print(pupils % 16)
---
3.125
3
2
```

- `/` divides exactly, and always gives a decimal.
- `//` : how many times does it *fit*? (3 full buses)
- `%` : what is *left over*? (2 pupils)

::: Time
? A film lasts 137 minutes. How many hours and minutes is that?
137 // 60 = 2 and 137 % 60 = 17
= 2 hours 17 minutes
:::

::: Coins
? You need 87p. How many 20p coins, and what is left over?
= 87 // 20 gives 4, and 87 % 20 gives 7
:::

## Four sorts of box

| Type | Example | Remember |
| **int** | 42, −7 | whole numbers |
| **float** | 3.5, 2.0 | with a point |
| **str** | "42", "Leeds" | in quotation marks |
| **bool** | True, False | with a capital letter |

```py
print(3 + 4)
print("3" + "4")
print("ha" * 3)
---
7
34
hahaha
```

**+** means "add" for numbers, but "stick together" for texts.

::: Which type?
? a) phone number 0113 … b) goals c) price d) *has paid*
= a) str: it begins with 0, and you never add it up b) int c) float d) bool
:::

## The machine speaks to you

```py
# input: Amira
# input: 2014
name = input("Name? ")
year = int(input("Born in? "))
age = 2026 - year
print("Hello", name)
print("This year you turn", age)
---
Hello Amira
This year you turn 12
```

`input()` **always** gives a text. If you want to calculate, wrap it in `int( )` or `float( )`.

::: Crash
? What happens if she types *twenty*?
= `ValueError`: Python cannot turn the word into a number. The program stops
:::

## Understanding error messages

Read the **last** line first. Then the line number.

| Message | Usually it means |
| `NameError: name 'scroe' is not defined` | a slip of the pen, or you use it before it exists |
| `SyntaxError` | a bracket, a quotation mark or a colon is missing, often in the line *before* |
| `TypeError: can only concatenate str …` | text + number |
| `IndentationError` | the spaces at the start don’t fit |

::: Which message?
? a) `print("Hi"` b) `total = "5" + 5` c) `Total = 3`, then `print(total)`
= a) SyntaxError b) TypeError c) NameError: capital and small letters are different
:::

## Good names, bad names

::: What is allowed? What is sensible?
? a) `2nd_player` b) `high_score` c) `high score` d) `x` e) `class`
= a) no: it starts with a digit b) allowed and good c) no: there is a gap in it d) allowed, but what does it mean? e) no: Python needs this word itself
:::

## Small project: tuck shop receipt

```py
crisps = 3
juice = 2
cost = crisps  *45 + juice*  70
paid = 500
change = paid - cost
print("Cost:", cost, "p")
print("Change: £", change // 100, "and", change % 100, "p")
---
Cost: 275 p
Change: £ 2 and 25 p
```

::: Why pence, and not pounds?
? Why does the program use 45 and not 0.45?
= Whole numbers are exact. With decimals tiny errors creep in: in Python 0.1 + 0.2 gives 0.30000000000000004. Banks also like to count in pence
:::
