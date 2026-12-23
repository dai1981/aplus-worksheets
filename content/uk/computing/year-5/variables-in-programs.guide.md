## The scoreboard at the cricket ground

On a village cricket ground there hangs a board: **RUNS**. The word is painted on, and never changes. The number underneath hangs on two hooks, and a boy keeps changing it.

- The painted word is the **name** of the variable.
- The number on the hooks is its **value**.

There is only room for one number. When a new one goes up, the old one comes down. It is gone.

::: What hangs there?
? *set runs to 0. change runs by 4. change runs by 1. change runs by 6.*
0 → 4 → 5 → 11
= 11
:::

## Set or change?

| set score to 10 | change score by 10 |
| *Make* it 10, whatever was there | Put 10 *more* on |
| forgets the past | needs the past |

::: The difference
? Score is 25. What is it after a) *set score to 10*, b) *change score by 10*, c) *change score by −10*?
= a) 10 b) 35 c) 15
:::

::: What a mean bug!
? In a game you get 5 points for every apple. But the score never goes above 5.
= There is *set score to 5* instead of *change score by 5*
:::

## The name matters

::: Which program do you understand?
A: *set x to 3. change x by −1. if x = 0 …*
B: *set lives to 3. change lives by −1. if lives = 0 …*
= B. The computer does not care. The people who read it do, and that includes you in three weeks
:::

## Two variables, and a trap

Look at the board of a shop. *price* is 4, *total* is 0.

```blocks
set price to 4
set total to 0
change total by price
change total by price
set price to 10
```

::: What is *total* now?
total: 0 → 4 → 8
Then only *price* is changed.
= 8. It does not work it out again later: **total** remembers the number, not where it came from
:::

## Swap two cups

There is juice in cup A, and milk in cup B. How do you swap them? You need a **third** cup!

```blocks
set A to 5
set B to 9
set spare to A
set A to B
set B to spare
```

| Step | A | B | spare |
| start | 5 | 9 | – |
| set spare to A | 5 | 9 | 5 |
| set A to B | 9 | 9 | 5 |
| set B to spare | 9 | 5 | 5 |

::: Do without the third cup?
? What would happen with only *set A to B, set B to A*?
A becomes 9. Then B becomes A, and that is 9 as well.
= Both are 9. The 5 is lost for ever
:::

## Where do you need variables?

::: Find the variables in a racing game
= speed, time, lap, position, fuel … everything that **can change** while you play
:::

::: And in a quiz?
? *Ask "What’s your name?" Say "Hello," and the name.*
= The answer is stored in a variable too. It can hold words, not only numbers
:::

## Start clean

The most common mistake of all: somebody plays your game a second time, and begins with 40 points! Why? Nobody took the numbers down from the board.

> **Always** put it at the top, under the green flag: *set score to 0, set lives to 3.*

::: A countdown
? Write a program that counts from 10 to 0.
= *set t to 10. repeat 10: say t, wait 1 second, change t by −1. Then say "Lift-off!"*
:::
