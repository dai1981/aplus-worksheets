## The whiteboard in the canteen

*Pies left:* **24**. Someone buys two. Aunty Bev wipes away the 24 and writes **22**. The words *Pies left* stay. The number changes.

That's a **variable**: a **name** that stays, and a **value** that can change. Only one value fits on it. The old one is gone.

## Two sorts of blocks

| Block | What Aunty Bev does |
| **set** pies to 24 | wipes, writes 24. It doesn't matter what was there |
| **change** pies by −2 | looks what's there, works it out, writes the new one |

::: What's on the board?
```blocks
set pies to 24
change pies by -5
change pies by 12
set pies to 10
change pies by -1
```
24 → 19 → 31 → **10** → 9
= 9. *set* throws everything that came before away
:::

## Trace with a pencil

Never keep it in your head. One line per step:

| Step | lives | score |
| set lives to 3 | 3 | |
| set score to 0 | 3 | 0 |
| change score by 10 | 3 | 10 |
| change lives by −1 | 2 | 10 |

::: Go on
? *change score by 5, change lives by −1, change score by 10*
= lives 1, score 25
:::

## A good name saves an hour

*x, thing, stuff2* or **score, lives, pies_left**? The computer doesn't care. You do, next week.

::: Which name?
? A variable counts how many seconds are left.
= *seconds_left* or *time_left*, not *t* and not *seconds* alone (gone by, or left?)
:::

## Where was it set?

In a game the score starts at 57. Why? Because it's still there from last time! At the **start** of every game: *set score to 0*.

::: Find the mistake
```blocks
forever
  set score to 0
  if touching mango then
    change score by 1
```
= It's set back to 0 in every round, so it never gets past 1. *set* has to go **above** the forever
:::

## Values that people type in

*ask "What's your name?"* → the variable **answer** holds *Jack*. Variables can hold words as well as numbers. *say (join "G'day " answer)* → *G'day Jack*.

::: Change it by 1?
? Can you do *change name by 1*?
= No. With words you can't count
:::

## Run the canteen

Play a morning at the canteen with three variables: *pies, juices, money*. One of you calls out what happens (*"Two pies at $4!"*), the other writes the blocks (*change pies by −2, change money by 8*) and keeps the table. At the end count the real counters and play money. Does it match your table? If not: at which step did it go wrong?
