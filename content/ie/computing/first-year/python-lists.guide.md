## One name, many values

A camogie team has a panel of 25. Nobody wants 25 variables called player1, player2 and so on. A **list** keeps them all under one name and in order.

```py
scores = [12, 7, 15, 9]
print(scores[0])
print(scores[2])
print(len(scores))
---
12
15
4
```

!cells 12 7 15* 9 | scores[2] is the third value. The small numbers are the indexes, and they start at 0.

Why 0? An index says **how many steps you take from the front**. The first item is no steps away.

That gives two rules that settle nearly every question:

- The last index is `len(scores) - 1`. Here it is 3.
- `scores[4]` does not exist. Python answers with `IndexError: list index out of range`.

There is also a short cut from the other end: `scores[-1]` is the last item, `scores[-2]` the one before it.

## Reading, changing, adding, removing

| What you want | Code | The list afterwards |
| change one value | `scores[1] = 8` | 12, 8, 15, 9 |
| add at the end | `scores.append(20)` | 12, 8, 15, 9, 20 |
| take out a value | `scores.remove(15)` | 12, 8, 9, 20 |
| take out by index | `scores.pop(0)` | 8, 9, 20 |
| put in order | `scores.sort()` | 8, 9, 20 |

Each row carries on from the one above. Look at `pop(0)`: when the first item leaves, all the others move up, and their indexes change with them.

## Walking through a list

There are two ways to visit every item. Use the first unless you need to know the position.

```py
scores = [12, 7, 15, 9]
for s in scores:
  print(s)
```

```py
scores = [12, 7, 15, 9]
for i in range(len(scores)):
  print("Match", i + 1, ":", scores[i])
---
Match 1 : 12
Match 2 : 7
Match 3 : 15
Match 4 : 9
```

In the first loop `s` is a **value**. In the second, `i` is an **index**. Mixing them up is the most common mistake with lists: `scores[s]` would look for index 12.

## Three patterns worth knowing by heart

**Add up.** Start a total at 0 and add each value.

**Count.** Start a counter at 0 and add 1 whenever the condition is true.

**Find the largest.** Begin with the first item, not with 0, and replace it when you meet something larger.

```py
temps = [-3, -1, -6, -2]
warmest = temps[0]
cold = 0
for t in temps:
  if t > warmest:
    warmest = t
  if t < -2:
    cold = cold + 1
print(warmest, cold)
---
-1 2
```

If `warmest` had started at 0, the program would have reported 0 °C on a day that never came. Frosty numbers are a good test for this kind of code.

::: How to answer a trace question
? data = [6, 11, 4, 9] and the loop is “for v in data: if v > 5: c = c + 1”, with c = 0 before it. What is c?
6 is more than 5, so c = 1
11 is more than 5, so c = 2
4 is not
9 is more than 5, so c = 3
= c is 3. The program counts the items. It does not add them up.
:::

## Where people slip

- They answer `nums[1]` with the first value. Put your pencil on the first item and say “zero”.
- They write `list.append(5)` with the word *list*. Use the name of your own list.
- They confuse the biggest value with where it stands. `max(scores)` gives 15, `scores.index(15)` gives 2.
- They use `=` to copy. After `b = a` both names mean the same list, so a change in one shows up in the other. `b = a.copy()` makes a second list.

## Where you meet it in the course

Lists (or arrays) are named in Strand 3 of the Coding short course. A playlist, a quiz with its questions, the high-score table of a game: if your project has *several of the same thing*, it wants a list.

## Check yourself

1. towns = ["Boyle", "Birr", "Bantry"]. What is towns[1]?
2. A list has 18 items. What is the index of the last one?
3. n = [2, 5], then n.append(7), then n[0] = 4. What is in the list now?

*Answers: 1. Birr. 2. 17. 3. [4, 5, 7].*
