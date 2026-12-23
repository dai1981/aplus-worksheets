## Start with the output, not with the code

Most beginners open the editor and start typing. Professionals first ask: *What should come out in the end?* From there they work backward.

1. **Output:** what does the user need to see?
2. **Input:** what do I have to know for that?
3. **Process:** how do I get from the one to the other?

::: An electric bill
? A program should print how much a family has to pay. A kilowatt-hour costs 15 cents, and there is a basic fee of $12.
Output: the amount in dollars
Input: the old and the new number on the meter
Process: used = new − old, cost = 12 + used × 0.15
= The *used* energy is neither input nor output. It is an in-between result, and so it belongs to the process.
:::

Write it as a small table before you program. In a test this **IPO table** already earns points.

| Input | Process | Output |
| old, new | used = new − old; cost = 12 + 0.15 × used | cost |

## Abstraction: leave out, but the right things

A subway map is wrong. The real tracks have curves, and the distances are different. Still it is better than a satellite picture, because it answers *one* question: where do I change trains?

So abstraction always depends on the **purpose**.

| The same car for … | important | leave out |
| a racing game | speed, grip, picture | owner, insurance |
| a parking garage | license plate, time of arrival | color, horsepower |
| a repair shop | model, mileage, defects | who sits in the back |

::: Too much left out
? A delivery app plans routes with only the straight-line distance. What will go wrong?
Rivers, one-way streets, and traffic jams are missing.
= The model is too simple for its purpose. Abstraction is a *decision*, and it can be a bad one.
:::

## Decomposition: a structure diagram

Cut a problem until each piece is so small that you could explain it in one sentence.

!tree Quiz_game(Start(Load,Name),Play(Ask,Check),Finish(Show,Save)) | A structure diagram shows what belongs to what. It does not show the order or any conditions.

Each box at the bottom becomes a function. Three people can start working at the same time.

*How do you know that you cut in the right places?* A good piece has **one** job, and you can **test it alone**. "Check" gets an answer and gives back right or wrong. That can be tested without a finished game.

## Algorithmic thinking: is it exact enough?

An algorithm needs steps that

- mean **exactly one thing** ("add a little salt" fails)
- are in the **right order**
- come to an **end**
- also work in **strange cases**

::: Find the hole
? "Go through the list and remember the largest number. Start with 0."
Try it with −5, −2, −8.
= It gives 0, which is not in the list. Start with the first item.
:::

Such strange cases are called **edge cases**: an empty list, only one item, all the same, negative numbers, the largest allowed value. Get into the habit of asking for them first.

## Reading a flowchart

!chart Start ; /INPUT_n ; ?n_MOD_2_=_0? => n_=_n_/_2 => n_=_3n_+_1 ; /OUTPUT_n ; End | Rounded: start and end. Slanted: input and output. Rectangle: process. Diamond: decision.

::: Three inputs
? What comes out for 8, 7, and 1?
8 is even → 4. 7 is odd → 22. 1 is odd → 4.
= 4, 22, 4
:::

Repeat this step again and again, and you always seem to end at 4, 2, 1. Whether that is true for *every* number, nobody has been able to prove since 1937!

## Compare two solutions

For the same problem there are often several algorithms. Task: add up all whole numbers from 1 to n.

- **A:** a loop that adds n times
- **B:** the formula n × (n + 1) ÷ 2

```py
n = 1000
total = 0
for i in range(1, n + 1):
    total += i
print(total, n * (n + 1) // 2)
---
500500 500500
```

Both are *correct*. But A needs 1,000 additions, and B only three steps, even for a billion. Ask about each algorithm: Is it **correct**? Is it **fast**? Can others **understand** it?

**Practice on real life:** plan a school dance. Draw the structure diagram, write down for each piece the input and output, and mark where one group has to wait for another one. This is exactly what software teams do on Monday mornings.
