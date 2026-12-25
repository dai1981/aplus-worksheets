## The school van

The van starts only when the key is turned **and** the seat belt is on. It beeps when a door is open **or** the lights were left on. The heater is **not** allowed when the window is down. Three little words, and each one is a tiny piece of electronics: a **gate**.

!gate AND OR NOT | Two doors one after the other, two doors side by side, and a door that does the opposite

## Truth tables

| A | B | A AND B | A OR B |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

AND says 1 only once. OR says 0 only once. Remember those two and you know the whole table.

::: Tea or coffee?
? In the café "tea or coffee" means one of them. And in a computer?
= OR is also true if both are. "One but not both" has its own name, XOR
:::

## Gates in a row

!flow A and B go in ; AND gives an answer ; OR takes it together with C ; Q | Q is (A AND B) OR C

::: One line at a time
? A = 1, B = 0, C = 1. And then A = 1, B = 0, C = 0.
= A AND B is 0. 0 OR 1 = 1. In the second case 0 OR 0 = 0
? For how many of the eight rows is the answer 1?
= C is 1 in four rows: always 1. Of the other four, only A = B = 1 works. That makes 5
:::

With three inputs you need 2 × 2 × 2 = 8 rows. Write them as binary numbers from 000 to 111, and you will not forget one.

## Brackets change the meaning

::: Who gets into the pool?
? *(child OR student) AND paid* and *child OR (student AND paid)*. A child who has not paid comes along.
= First: 1 AND 0 = 0, stays outside. Second: 1 OR … = 1, gets in for nothing
:::

Without brackets, NOT is done first, then AND, then OR.

## The trap with NOT

"Not (raining or cold)" is the same as "not raining **and** not cold". The OR turns into an AND.

::: Turn it round
? Say *NOT (tired AND hungry)* without the bracket.
= *not tired OR not hungry*. One of them is enough
:::

## In Python

```py
rain = 3
wind = 60
print(rain < 5 and wind < 50)
print(rain < 5 or wind < 50)
print(not wind < 50)
---
False
True
True
```

Each side needs its own comparison. *if day == "Sat" or "Sun"* looks right, but Python reads the second half as "or something that is not empty", and that is always true.

## A gate from the garden

Build an AND: two people hold the two ends of a hose, and each can bend it. Water comes only when **both** let go. Now an OR: two hoses into one bucket.

## At home

Look for the logic in the machines at your place. The microwave: door closed AND time set. The smoke alarms that are linked: this one OR that one. The fridge light: NOT closed. For each one, write down its truth table and test it, as far as you may.

## Try it yourself

A greenhouse opens its roof when it is hot and not raining, or when somebody presses the button. Write the expression, draw it with gates, and fill in the eight rows. In which row does it rain in on the tomatoes?
