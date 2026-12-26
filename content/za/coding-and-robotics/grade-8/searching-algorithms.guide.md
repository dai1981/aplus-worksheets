## Where is the key?

You have lost your key. You look in one pocket after another until you have it. That is **linear search**: always works, sometimes takes long.

Now you are looking for *Mokoena* in a class list in alphabetical order. You do not begin with A. You open it in the middle, see *Khumalo*, know: further back. That is **binary search**.

| | Linear | Binary |
| Must it be sorted? | no | **yes** |
| How? | one after another | always halve |
| 1 000 names, worst case | 1 000 looks | 10 looks |

::: Which one?
? A robot looks for the red ball among twelve that lie about anyhow.
Not sorted.
= linear
:::

## Halving, step by step

You are looking for 58 in [6, 13, 21, 34, 47, 58, 72, 85, 91].

The positions are 0 to 8. Middle: (0 + 8) ÷ 2 = 4. There is 47. 58 is larger, so positions 5 to 8 remain. Middle: (5 + 8) ÷ 2 = 6,5, rounded **down** to 6. There is 72. 58 is smaller, so only position 5 is left: 58. Found, after three looks.

!cells 6 13 21 34 47! 58 72 85 91 / 6~ 13~ 21~ 34~ 47~ 58 72! 85 91 / 6~ 13~ 21~ 34~ 47~ 58* 72~ 85~ 91~ | orange: looked at; grey: out of the game; green: found

::: Now you
? The same list, you are looking for 21. Which numbers are looked at?
47; then positions 0 to 3, middle 1: 13; then positions 2 to 3, middle 2
= 47, 13, 21
:::

Beware: the middle is counted by *positions*, not by the size of the numbers. And the one in the middle itself is out afterwards.

## Why it is so fast

Each look throws away *half*. 1 000 → 500 → 250 → 125 → 63 → 32 → 16 → 8 → 4 → 2 → 1. Ten steps. Twice as many names need just **one** step more. For a million it is about twenty.

::: How many steps?
? A sorted list with 64 names
64 → 32 → 16 → 8 → 4 → 2 → 1
= at most 7 looks
:::

## And yet linear is not stupid

- The list is short: it does not matter.
- It is not sorted, and you search only once: sorting would take longer.
- What you want is probably right at the front.

::: Best case
? What is the smallest number of looks a linear search can need?
= one, if the thing is at the very beginning
:::

And if it is **not** there? Linear must look at everything to be sure. Binary stops when nothing is left over.

## In Python

```py
names = ["Anele", "Buhle", "Carl", "Dineo"]
wanted = "Carl"
place = -1
for i in range(len(names)):
    if names[i] == wanted:
        place = i
print(place)
---
2
```

The −1 at the beginning is a trick: it remains if nothing has been found, for there is no place −1.

## Robots search differently

A robot in a maze has no list. It might always keep its hand on the *right-hand* wall: slow, but in many mazes it gets out. That is a linear search for the exit. Or it draws a map and next time knows a shorter way. Think about it: what would “sorting” mean for a robot?

## The dictionary race

Two teams, a thick dictionary, English or isiZulu. A judge calls out a word. Team A has to page through from the front, team B may halve. Count not the seconds but the **looks**: how many times was a page read? Play five rounds and enter the results in a table. Then play a round with a pile of *unsorted* cards. What does team B say now? Write one sentence for each team on when it is the better one.
