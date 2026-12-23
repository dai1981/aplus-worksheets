## A box with a name on it

How does a game know your score? It keeps the number in a **variable**. Think of a box. On the outside there is a *name*, inside there is a *value*.

!draw 200 84 ; r 60 30 80 46 #fbe3b5+O 6 ; t 100 22 "score" 16 G ; t 100 61 "0" 22 | At the start of the game

There are two blocks that work with the box:

- **set** score to 10: throw out what is in the box and put in 10.
- **change** score by 3: look inside, add 3, put the new number back.

```blocks
set score to 10
change score by 3
change score by -5
say score
```

::: Look into the box after each line
? What does the sprite say?
set to 10 → 10
change by 3 → 10 + 3 = 13
change by −5 → 13 − 5 = 8
= 8
:::

The box has no memory of the past! The 10 and the 13 are gone.

## Set or change?

That is the most common mix-up. Compare:

| Program | Value at the end |
| set lives to 3, **set** lives to 1 | 1 |
| set lives to 3, **change** lives by 1 | 4 |

::: Which one do you need?
? (a) The game starts again. (b) You caught a star, worth 5 points. (c) You bumped into a ghost and lose a life.
= (a) *set* score to 0. (b) *change* score by 5. (c) *change* lives by −1.
:::

**Forgotten start:** Omar's game begins with a score of 40. Why? The number is left over from the last time. He forgot *set score to 0* at the very top.

## Good names

What does *x* mean? What does *thing2* mean? In a week you will not know any more. Choose names that explain: *score, lives, time left, player name*. A variable can hold **words**, too: set *player name* to "Ada."

## Variables in a loop

```blocks
set coins to 6
repeat 4
  change coins by 3
say coins
```

| Round | coins before | coins after |
| start | | 6 |
| 1 | 6 | 9 |
| 2 | 9 | 12 |
| 3 | 12 | 15 |
| 4 | 15 | 18 |

Such a table is called a **trace table**. With a bit of practice you can see the short way: 6 + 4 × 3 = 18.

::: Backward
? A program starts with *set points to 5*. A loop runs 3 times. At the end points is 17. By how much does it change each time?
17 − 5 = 12 in three rounds. 12 ÷ 3 = 4.
= change points by 4
:::

## Moving a value from one box to another

`set a to b` *copies*. The value of b goes into a, and b keeps it.

::: A trap
? set a to 2, set b to 7, set a to b, set b to 1. What is in a and in b now?
a gets a copy of 7. Then b becomes 1. Does a change, too? No, it is a copy.
= a is 7, b is 1.
:::

**A puzzle for clever heads:** You want to *swap* what is in two boxes, a and b. If you say "set a to b, set b to a," both are the same! Why? What helps? *(A third box: set help to a, set a to b, set b to help. It is like swapping juice and milk between two glasses.)*

## Where variables hide

- The battery: 83 percent
- The volume of a song
- The number of people in a parking garage: +1 at the entrance, −1 at the exit
- Your steps today

::: The parking garage
? 120 spaces. In the morning it is empty. 45 cars come, 12 leave, 30 come. What is in the variable *free*?
120 − 45 = 75, then 75 + 12 = 87, then 87 − 30 = 57
= 57
:::

## Plan your own game

Which three variables does a game need in which you catch falling apples? For each one write: name, start value, when does it change, by how much? If your plan fits into this little table, half of the program is done.
