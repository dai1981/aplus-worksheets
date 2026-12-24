## Lamington factory

A tray has 3 rows with 4 lamingtons in each. The machine has to dip every single one.

```blocks
repeat 3
  go to the next row
  repeat 4
    dip a lamington
  ring the bell
| A loop in a loop. The inner one runs all the way through, each time.
```

::: How often does the bell ring, how many are dipped?
? The bell is in the **outer** loop only.
= 3 rings, 3 × 4 = 12 lamingtons
:::

## Watch the mouths

What matters is **in which mouth** a block is standing. Move the bell just one step further in:

```blocks
repeat 3
  repeat 4
    dip a lamington
    ring the bell
| Now it's inside both.
```

::: And now?
= It rings 12 times. Poor ears!
:::

::: And right at the bottom, outside both loops?
= Just once, when it's all done
:::

## Not all twos are nested

```blocks
repeat 3
  clap
repeat 4
  stamp
| One after the other, not one in the other.
```

::: How many sounds?
= 3 + 4 = 7. **After** each other: add. **Inside** each other: multiply
:::

## Draw rows of stars

You want this:

```text
* * * * *
* * * * *
```

::: Which numbers?
? *repeat ▢: (repeat ▢: print star), new line*
= outside 2, inside 5
:::

And what if you swap the numbers? You'd get 5 rows of 2. Just as many stars, but another picture.

## Trace it with a table

*repeat 2: say "hip", repeat 3: say "ray"*

| Outer round | You hear |
| 1 | hip ray ray ray |
| 2 | hip ray ray ray |

::: How many words altogether?
? One round has 1 + 3.
= 2 × 4 = 8
:::

## Loops all around

Terms in a year, weeks in a term, days in a week. Laps at a swimming carnival: *repeat 4 swimmers: repeat 2 laps*. A picket fence, a brick wall, a song with verses and a chorus.

## Tile designer

On squared paper design a tile of 3 × 3 squares. Now write a program with a loop in a loop which lays 4 rows of 5 tiles. How many tiles do you need? How many coloured squares, if each tile has 4? Then change **one number** in the program and let your partner say which one it was, only by looking at the new floor.
