## The three signs, and three more

A condition compares two values. The answer is *true* or *false*, and nothing in between.

| Sign | Meaning | True for score = 10? |
| score > 10 | more than 10 | false |
| score < 10 | less than 10 | false |
| score = 10 | exactly 10 | true |
| not score = 10 | anything but 10 | false |

What if 10 should count as well? Say, "**at least** 10." In whole numbers this is the same as score > 9.

::: Words into signs
? (a) You need at least 8 stickers. (b) No more than 4 people in the boat. (c) Over 100 degrees.
(a) 8 is enough, so more than 7. (b) 4 is still fine, so less than 5.
= (a) stickers > 7. (b) people < 5. (c) temperature > 100.
:::

## Test the edges

Draw a number line and look at the place where *false* turns into *true*.

!line 5 15 1 11 12 13 14 15 | The dots show whole numbers for which *score > 10* is true. 10 is not one of them.

A tester tries **three** numbers: 9, 10, 11. If all three do the right thing, your condition is most likely right.

## More than two ways

"If – else" has two ways. For three ways you put a second *if* into the *else*.

```blocks
if score > 90 then
  say Gold!
else
  if score > 60 then
    say Silver!
  else
    say Bronze!
```

::: Send three players through
? Who gets what: Ana 95, Ben 61, Cem 60?
Ana: 95 > 90 is true. Ben: 61 is not over 90, but over 60. Cem: 60 is not over 60.
= Gold, silver, bronze
:::

**The order counts!** Suppose we ask *score > 60* first. Ana has 95, that is over 60 too, and she would get silver. So begin with the *highest* bar.

## Two conditions at once

- **and:** *both* must be true.
- **or:** *one* is enough (or both).

| | key = yes | key = no |
| **door code right** | *and*: open · *or*: open | *and*: closed · *or*: open |
| **door code wrong** | *and*: closed · *or*: open | *and*: closed · *or*: closed |

::: The roller coaster
? You may ride if height > 47 **and** age > 7. Lea is 50 inches tall and 7 years old.
Height: true. Age: 7 > 7 is false. True *and* false is false.<!--wrong-->
= No, not yet.
:::

::: Free entry
? Free on Sundays **or** for children under 6. Today is Tuesday. Tim is 4. Does he pay?
Sunday: false. Under 6: true. One is enough.
= No, he gets in free.
:::

*Careful:* in everyday language we say, "Dogs and cats are free." A program would need *animal = dog **or** animal = cat*. No animal is a dog and a cat at the same time!

## Find the bug

The sprite has 0 lives, and the game goes on. The program says:

```blocks
if lives < 0 then
  stop the game
```

::: What is wrong?
? Lives go 3, 2, 1, 0.
Is 0 < 0? No. The game would only stop at −1.<!--wrong-->
= It must be *lives < 1* or *lives = 0*.
:::

And another one: *if name = "ada" then say "Hello, boss!"* Ada types "Ada" and gets no greeting. Some languages see a big A and a small a as different.

## In a loop it becomes a guard

One *if* asks one time. Put it in a **forever** loop, and it watches all the time: *forever: if touching a ghost, then change lives by −1.* If you lose all your lives in one second, you know why: the loop asks 30 times per second! A small *wait 1 second* after losing a life solves the problem.

## Design a machine

A snack machine: juice costs $2. Write the conditions for these cases: (a) too little money, (b) exactly enough, (c) too much money, (d) the juice is sold out. Which one must the machine check **first**, so that nobody loses money?
