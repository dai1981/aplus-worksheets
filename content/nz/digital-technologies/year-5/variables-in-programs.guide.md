## The board at the netball court

Somebody stands at the board and turns the numbers. The board has a **name**, HOME. It has a **value**, for now 12. After the next goal the name is the same and the value is 13. The 12 is gone. Nobody can see it any more.

A **variable** is a board like that inside the program.

## Set and change

| Block | What happens | home was 12 |
| set home to 0 | rubs it out and writes a new number | 0 |
| change home by 1 | adds to what is there | 13 |
| change home by -2 | takes away | 10 |

::: When which?
? A new game starts. A goal is scored. The referee takes back a goal.
= Set to 0. Change by 1. Change by -1
:::

## Follow it down the page

Never try it all at once. Write the value beside each line.

```blocks
set feijoas to 6
change feijoas by 5
change feijoas by -3
set feijoas to 2
change feijoas by 4
say feijoas
```

::: What does it say?
? Do it with a pencil.
= 6, 11, 8, **2**, 6. It says 6. The *set* in the fourth line wiped out everything that was before it
:::

A quick way: look for the **last** *set*, and begin there.

## In or out of the loop

::: Two programs
? A: *set coins to 0, repeat 5: change coins by 3.* B: *repeat 5: set coins to 0, change coins by 3.* What is coins at the end?
= A: 3, 6, 9, 12, 15. B: only **3**, because every round begins at 0 again
:::

B is one of the most common bugs there is. The board is wiped before every goal.

## Give it a proper name

*x* tells nobody anything. *lives*, *metres_paddled* and *birds_seen* do. Somebody else will read your program, and in three weeks that somebody is you.

::: Good name?
? A water-tank program has the variables *number*, *number2* and *thing*. Give them better names.
= For example *litres_now*, *litres_full*, *days_without_rain*
:::

## A variable that decides

```blocks
set litres to 400
repeat 3
  change litres by -90
if litres < 150
  say "Short showers, please!"
```

::: What happens?
? What is litres after the loop? Does it say anything?
= 400 − 270 = 130. 130 < 150 is true, so yes: "Short showers, please!"
:::

## Not only numbers

A variable can hold a word: *name = Tamati*. Then **join "Kia ora " and name** makes "Kia ora Tamati". Change the value, and the same line greets somebody else.

## For families

Any game with a score works. Let your child keep it with *set* and *change* cards and say each one aloud. Then ask: "What must I do at the start of the next game?" Forgetting to set a variable at the beginning is what makes a game start with 47 points.
