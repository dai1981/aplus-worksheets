## Going round in circles, on purpose

Drive a square: forward, right, forward, right, forward, right, forward, right. Eight lines. With a loop it is three:

```py
for i in range(4):
    print("forward")
    print("right")
---
forward
right
forward
right
forward
right
forward
right
```

If the square is to become a hexagon, you change *one* number (and the angle). That is the reason for loops: write less, change easily.

## range: the last one is missing

`range(4)` gives 0, 1, 2, 3. `range(2, 6)` gives 2, 3, 4, 5. `range(0, 10, 3)` gives 0, 3, 6, 9. The **stop** number is never included. Think of a fence: it stands *in front of* that number.

::: How many rounds?
? `for i in range(5, 12)`
12 − 5
= 7 rounds: 5, 6, 7, 8, 9, 10, 11
:::

::: The last one?
? `for i in range(1, 10, 4)`
1, 5, 9; the next would be 13
= 9
:::

## for or while?

**for**: you know beforehand *how often*. **while**: you know *until when*, but not how long it takes. A robot does not know how far away the wall is:

```py
distance = 50
steps = 0
while distance > 20:
    distance = distance - 8
    steps = steps + 1
print(steps, distance)
---
4 18
```

::: Follow it
? What values does *distance* take?
50, 42, 34, 26, 18; at 18 the condition is false.
= four steps, and the robot stands 18 cm from the wall
:::

## The loop without end

```py norun
n = 5
while n > 0:
    print(n)
```

Nothing changes n. It prints 5 until somebody pulls the plug. Emergency brake: **Ctrl + C**. Ask yourself at every `while`: *Which line sees to it that it stops some day?*

In robotics there is one exception. `while True:` is *supposed* to run for ever there: read the sensor, decide, drive, read again.

## Collecting in a loop

First an empty box, then add something in each round, and look at the result only **after** the loop.

```py
total = 0
for day in range(1, 6):
    total = total + day * 2
print(total)
---
30
```

::: What if `print(total)` were indented?
= It would be carried out in every round: 2, 6, 12, 20, 30.
:::

## A loop in a loop

```py
for row in range(3):
    line = ""
    for bead in range(4):
        line = line + "o"
    print(line)
---
oooo
oooo
oooo
```

The inner one runs *completely* for each single round of the outer one: 3 × 4 = 12 beads. Clocks work like this: sixty minutes go by for every single hour.

::: How often?
? outer loop `range(5)`, inner loop `range(6)`
5 × 6
= 30 times
:::

## One too many, one too few

This mistake has a name of its own: **off by one**. Whoever wants to print 1 to 10 needs `range(1, 11)`. Test with a tiny number: if it works for 2, it usually works for 2 000.

## The pattern maker

Ndebele walls and baskets from KwaZulu-Natal are full of repetition within repetition. Choose a real pattern. Mark which piece is repeated, how many times, and what changes from row to row. Then write a program with two loops that prints it with signs such as `#`, `.` and `o`. Change one number and look at the new pattern: is it still beautiful? Keep the version with which you surprised yourself.
