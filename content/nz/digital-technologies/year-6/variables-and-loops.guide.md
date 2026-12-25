## Eels in the trap

Every morning for a week a ranger empties the trap, counts the tuna and lets them go. She keeps one number: how many so far. A variable in a loop does the same.

```blocks
set tuna to 0
repeat 4
  change tuna by 6
say tuna
```

| Round | tuna |
| before | 0 |
| 1 | 6 |
| 2 | 12 |
| 3 | 18 |
| 4 | 24 |

This is a **trace table**. It takes one minute and finds nearly every bug.

## The quick way, and its trap

Start + rounds × change. Here: 0 + 4 × 6 = 24.

::: Do not lose the start
? *set tuna to 9, repeat 5: change tuna by 3.*
= 9 + 5 × 3 = 24
? Hemi says 15. What did he forget?
= The 9 that were there at the beginning
? Marama says 12. And she?
= She went round only once: 9 + 3
:::

## Down to nothing

::: The water tank
? *set litres to 100, repeat 7: change litres by -15.* What is it at the end?
= 100 − 105 = −5. A tank with minus five litres! The sum is right and the program is wrong
? How do you repair it?
= Put a question in the loop: *if litres > 15 then change litres by -15*. Or repeat **until** there is not enough left
:::

A computer does not know what a tank is. You do.

## Two variables

```blocks
set day to 0
set total to 0
repeat 4
  change day by 1
  change total by day
say total
```

::: Two columns
? Trace both.
= day: 1, 2, 3, 4. total: 1, 3, 6, 10. It says 10
? What if the two lines in the loop change places?
= total: 0, 1, 3, 6. It says 6, because it adds the day before the day has moved
:::

## A loop in a loop

::: Baskets
? *repeat 3: (say "new row", repeat 5: plant a kūmara).* How many plants? How often do you hear "new row"?
= 3 × 5 = 15 plants, and 3 times
:::

## Doubling

Until now we have always **added** the same number. What if we multiply?

```blocks
set flax to 1
repeat 6
  set flax to flax × 2
say flax
```

1, 2, 4, 8, 16, 32, **64**. After 10 rounds it is 1024. A joke that everybody passes on to two others travels like that.

## For families

Do a trace with coins: a bowl is the variable, a dice says how many rounds, a card says how much. Let your child guess before each game with the quick rule and then check by doing it. When guess and bowl do not agree, somebody has forgotten the start.
