## The rule on the river

Whitebaiters know it by heart: the season has a first and a last day, there are hours when you may fish, and you must stay beside your net. A ranger who checks a net runs through the same questions in the same order, every time. That is an algorithm. It works for any net, on any river, with any ranger.

Three things make a list of steps into an algorithm:

- every step is **clear** (not "a while" but "10 minutes"),
- the **order** is fixed,
- it **ends**.

::: Is it one?
? *Mix flour, butter and sugar until it looks right, then bake it.*
= Not yet. "Until it looks right" is clear to Nana and to nobody else, and there is no time and no temperature
:::

## The same thing in three languages

In words: *Read a number. If you can halve it without a remainder, say "even", otherwise "odd".*

As pseudocode, which has no strict rules but looks tidy:

```text
INPUT n
IF n MOD 2 = 0 THEN
    OUTPUT "even"
ELSE
    OUTPUT "odd"
END IF
```

As a flowchart:

!chart Start ; /Input_n ; ?n_MOD_2_=_0? => Output_even => Output_odd ; End

And in Python, where MOD is written %:

```py
n = 9
if n % 2 == 0:
    print("even")
else:
    print("odd")
---
odd
```

::: What is left over?
? Work out 17 MOD 5, 20 MOD 4 and 3 MOD 8.
= 17 = 3 × 5 + 2, so 2. 20 = 5 × 4, so 0. 3 is smaller than 8: nothing fits, so 3 is left
:::

## Three building blocks, and no more

| Block | Say it as | On the river |
| sequence | first, then | first the date, then the time |
| selection | if, else | if the net is alone, write a note |
| iteration | again, as long as | do it for every net |

Every program ever written is made out of these three.

::: Name them
? *For each of the 12 nets: check the size. If it is too big, add 1 to the count. At the end, say the count.*
= Iteration (for each), selection (if), and sequence, because "say the count" comes after the rest
:::

## Two algorithms, one answer

You think of a number from 1 to 100. I want to find it.

*Plan A: is it 1? Is it 2? Is it 3? …* *Plan B: is it more than 50? More than 75? …*

::: How many questions at worst?
? Plan A? Plan B?
= A: up to 99 questions. B: each one throws away half, so 100, 50, 25, 13, 7, 4, 2, 1. That is 7
:::

Both are **right**. Only one is **efficient**. For ten numbers it does not matter. For all the number plates in New Zealand it does.

## Dry run: be the computer

```text
total ← 0
FOR day ← 1 TO 3
    total ← total + day × 2
NEXT day
OUTPUT total
```

| day | day × 2 | total |
|  |  | 0 |
| 1 | 2 | 2 |
| 2 | 4 | 6 |
| 3 | 6 | 12 |

::: Move one line
? What comes out if OUTPUT stands **inside** the loop?
= 2, 6 and 12: three lines instead of one
:::

## At home

Ask somebody for a recipe or a job they do without thinking: backing the trailer, making gravy, putting down a hāngī. Write it down as pseudocode, read it back, and count how often you hear "Oh, and before that you have to …". Every one of those was a missing step.

## Try it yourself

1. Draw a flowchart that reads three numbers and gives the biggest. (You need two diamonds.)
2. Test it with 4, 9, 2 and then with 5, 5, 5. The second test finds most mistakes.
