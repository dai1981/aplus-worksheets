## Be a pattern detective

You see 5, 9, 13, 17. What comes next? A detective doesn't guess. A detective looks at the **jumps**.

!jumps 5 +4 9 +4 13 +4 17 +4 21 | Every jump is 4. So the next number is 21.

A complete **pattern rule** has two parts: "Start at 5 **and** add 4 each time." If you only say "add 4", nobody knows where to begin.

## Patterns that repeat

Find the **core**, the shortest part that repeats: circle, circle, star | circle, circle, star.

::: Which shape is number 20?
? The core has 3 shapes: circle, circle, star.
Count by 3s: the 3rd, 6th, 9th, ... 18th shape is a star.
Number 19 is a circle. Number 20 is a circle.
= a circle
:::

You didn't draw 20 shapes. You used multiplication! That's the big step from Grade 2 to Grade 3.

## Patterns that grow: make a table

!draw 460 130 ; r 20 80 26 26 B+K ; r 46 80 26 26 B+K ; r 46 54 26 26 B+K ; r 130 80 26 26 B+K ; r 156 80 26 26 B+K ; r 182 80 26 26 B+K ; r 156 54 26 26 B+K ; r 182 54 26 26 B+K ; r 270 80 26 26 B+K ; r 296 80 26 26 B+K ; r 322 80 26 26 B+K ; r 348 80 26 26 B+K ; r 296 54 26 26 B+K ; r 322 54 26 26 B+K ; r 348 54 26 26 B+K ; t 46 28 "Figure 1" 15 ; t 170 28 "Figure 2" 15 ; t 322 28 "Figure 3" 15 | Each figure has 2 more squares than the one before.

| Figure | 1 | 2 | 3 | 4 | 5 |
| Squares | 3 | 5 | 7 | 9 | ? |

The table shows the rule faster than the picture: start at 3, add 2. So figure 5 has 11 squares.

::: Jump to figure 10
? How many squares does figure 10 have?
From figure 1 to figure 10 there are **9** jumps, not 10.
9 × 2 = 18
3 + 18
= 21 squares
:::

Those 9 jumps are the trap! You already stand on figure 1. Think of fence posts: 10 posts have only 9 spaces between them.

## Patterns that shrink

600, 550, 500, 450. Start at 600 and subtract 50. How long until it reaches 0? From 600 by 50s that's 12 jumps.

A candle that gets 2 cm shorter each hour, a bus card that loses $3 with each ride: the world is full of shrinking patterns.

## A hole in the pattern

::: Find the missing number
? 120, 145, ☐, 195
Look at what you know: from 120 to 145 is 25.
145 + 25 = 170. Check: 170 + 25 = 195. It fits.
= 170
:::

Always check on *both* sides of the hole.

## The same pattern in new clothes

A pattern can change its look without changing its rule. Growing towers, numbers in a table, claps, dots on a number line. If you go from one to the other, you *translate* the pattern. Try this one: 1 clap, 3 claps, 5 claps. Draw it with squares.

## A loop does the work

This is a repeat block. It writes your pattern for you.

```
number = 5
repeat 4 times:
    say number
    number = number + 4
```

It says 5, 9, 13, 17. What would you change to make it start at 10? What would you change to make it add 6? In Ontario, Grade 3 coders learn exactly this: **repeating events**.

## For grown-ups in Ontario

C1.1 to C1.4 ask children to describe, translate, extend and *predict*. On EQAO questions, the prediction is the hard part: "What is the 10th term?" Let your child explain why there are 9 jumps. Coding (C3) is part of Algebra in Ontario, and free block tools such as Scratch are enough to practise it.
