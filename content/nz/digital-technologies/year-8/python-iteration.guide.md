## Forty lengths

The swim coach does not write *swim a length* forty times. She writes *40 ×*. In Python, that is a **for** loop.

```py
for length in range(1, 5):
    print("length", length)
print("Out of the pool!")
---
length 1
length 2
length 3
length 4
Out of the pool!
```

The indented lines are repeated. The one at the edge comes once, at the end.

## range stops too soon, on purpose

| Write | You get |
| range(4) | 0 1 2 3 |
| range(1, 5) | 1 2 3 4 |
| range(2, 11, 3) | 2 5 8 |
| range(5, 0, -1) | 5 4 3 2 1 |

The last number is **never** in there. It is handy: range(4) gives exactly four rounds.

::: Write the range
? You want 10, 20, 30, 40, 50.
= range(10, 51, 10). With 50 at the end you would lose the 50. 51 or 60, both work
? What is the last number of range(3, 20, 4)?
= 3, 7, 11, 15, 19: it is 19
:::

## Collecting in a loop

```py
total = 0
for week in range(1, 4):
    total = total + week * 100
    print(week, total)
---
1 100
2 300
3 600
```

::: Move the first line
? What is printed if *total = 0* slips into the loop?
= 1 100, 2 200, 3 300. The money box is emptied each week
:::

## When you do not know how often: while

The kettle does not count. It heats **while** the water is below 100.

```py
height = 200
bounces = 0
while height > 20:
    height = height // 2
    bounces = bounces + 1
print(bounces, height)
---
4 12
```

::: Follow the ball
? Write down height after each bounce.
= 200, 100, 50, 25, 12. At 25 it still goes on because 25 > 20. At 12 it stops
? What does // do with 25?
= 25 ÷ 2 = 12.5, and the half is dropped: 12
:::

A *while* loop asks **before** every round. If the answer is no at the start, it does nothing at all.

## For ever and ever

::: Find the bug
? *x = 10*, then *while x > 0:* and inside only *print(x)*. What happens?
= x never changes, so it prints 10 until somebody pulls the plug (or presses Ctrl and C)
? And *x = 10, while x != 0: x = x - 3*?
= 10, 7, 4, 1, −2, −5 … It jumps over the 0 and never stops. x > 0 would be safer
:::

## for or while?

::: Choose
? *Ask for a password until it is right.* / *Print the seven days.* / *Halve a pizza until the piece is smaller than a coin.*
= while. for. while
:::

A question that helps: *Do I know the number of rounds before I start?*

## Loop in a loop

```py
for row in range(3):
    for post in range(4):
        print("#", end=" ")
    print()
---
# # # # 
# # # # 
# # # # 
```

Three rows of four: 12 fence posts. The empty *print()* starts the new row.

## At home

Your first savings program: start with an amount, add something every week in a loop, and stop when there is enough for the thing you want. Is it a *for* or a *while*? Change the weekly amount and see how much sooner you get there.

## Try it yourself

1. Print the 7 times table up to 70 with one loop.
2. How often must you fold a sheet 0.1 mm thick until it is higher than Aoraki (3724 m)? Guess first. A *while* loop tells you: 26.
