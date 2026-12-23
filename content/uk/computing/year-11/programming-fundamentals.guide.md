## Two divisions, one egg box

You have 27 eggs, and boxes for 6. How many boxes are full? `27 DIV 6` = 4. How many eggs are left over? `27 MOD 6` = 3.

| | 27, 6 | 40, 8 | 5, 9 |
| DIV (`//` in Python) | 4 | 5 | 0 |
| MOD (`%` in Python) | 3 | 0 | 5 |

::: The last column surprises many
= 5 eggs, boxes for 9: no full box, all 5 left over. If the first is smaller, MOD is simply the first number
:::

::: What is MOD good for?
? a) Is n even? b) Does 7 go into n? c) The last digit of n? d) What time is it 50 hours after 3 o’clock? (24 h)
(3 + 50) MOD 24 = 53 MOD 24
= a) n MOD 2 == 0 b) n MOD 7 == 0 c) n MOD 10 d) 5 o’clock
:::

::: Seconds into minutes and seconds
200 DIV 60 is 3, 200 MOD 60 is 20
= 3 min 20 s. This pair turns up in every second paper
:::

## The other signs

`^` is "to the power of" (`**` in Python). `==` asks, `=` stores. `!=` is "not equal to".

::: In the right order
? a) `2 + 3 * 4 ^ 2` b) `20 - 6 / 2` c) `17 MOD 5 * 2`
16; 3 × 16 = 48; 48 + 2 = 50
20 − 3 = 17
2 × 2 = 4
= a) 50 b) 17 c) 4 (MOD and × have the same rank: from left to right)
:::

## Variable or constant?

`const VAT = 0.2`: a value that stays the same while the program is running.

::: Two advantages, please
= It can’t be changed by accident. If the tax changes, you alter *one* line, not thirty. And `VAT` can be understood better than 0.2
:::

## Three building blocks, and nothing else

**Sequence, selection, iteration.** In 1966 two Italians, Böhm and Jacopini, proved that every program in the world can be built out of these three.

::: Which block?
? a) `if … then` b) three lines one below another c) `while` d) `switch … case` e) `for`
= selection, sequence, iteration, selection, iteration
:::

## Three loops in the exam language

```text
for i = 1 to 4          while x < 100          do
    print(i)                x = x * 2              x = x + 1
next i                  endwhile               until x == 10
```

::: What distinguishes the third?
= It runs **at least once**, because the question stands at the end. It is ideal for "ask until it is right"
:::

::: How often?
? a) for i = 3 to 9 b) for i = 0 to 7 c) for i = 10 to 1 step -3
a) 9 − 3 + 1 = 7
c) 10, 7, 4, 1
= a) 7 b) 8 c) 4. In the exam language the last number *is included*; in Python it isn’t!
:::

::: Translate into Python
? `for i = 1 to 12`
= `for i in range(1, 13):`
:::

## Selection: the order decides

```py
def ticket(age):
    if age < 5:
        return 0
    elif age < 16:
        return 4
    elif age >= 65:
        return 5
    else:
        return 8

print(ticket(4), ticket(5), ticket(16), ticket(65))
---
0 4 8 5
```

::: Swap the first two conditions. What happens?
= Everyone under 16 pays £4, even babies: *age < 16* catches them first. *age < 5* is never reached
:::

## All together: small change

```py
pence = 187
for coin in [100, 50, 20, 10, 5, 2, 1]:
    n = pence // coin
    pence = pence % coin
    if n > 0:
        print(n, "x", coin)
---
1 x 100
1 x 50
1 x 20
1 x 10
1 x 5
1 x 2
```

::: Follow *pence*
187 → 87 → 37 → 17 → 7 → 2 → 0
= One DIV, one MOD, one loop, one *if*, and there it is: a till
:::

::: And as a question?
? *Write a program that asks for a whole number again and again until 0 is entered, and then gives the sum.* What must stand *before* the loop?
= total = 0, and the first input (or a *do … until* loop, which does not need it)
:::
