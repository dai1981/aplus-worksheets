## The mail truck in Oodnadatta

A little mail truck stands in a grid of dusty streets. It can only do three things: **forward**, **turn left**, **turn right**. Now comes the tricky part: when it turns, it **doesn't move**. It only looks another way.

!robot 5 4 1,4,U F2 TR F3 goal=4,2 | Forward 2. Turn right. Forward 3.

::: Say what happens
? After *turn right*, on which square is the truck?
= On the same one as before. It just looks to the right now
:::

## Get into the truck

*Turn left* means: left **for the driver**. If the truck's driving towards you, its left is on **your** right! Trick: turn the page until the truck looks away from you.

::: Which way is it looking now?
? It's looking down. It turns right.
Turn the page upside down and have a look.
= To the left side of the page
:::

## Keep a trip book

Write one line for each step. Drivers do it too.

| Step | Square | Looks |
| start | 1 across, 4 down | up |
| forward 2 | 1 across, 2 down | up |
| turn right | 1 across, 2 down | right |
| forward 3 | 4 across, 2 down | right |

::: Fill in the last line
? Now add: *turn right, forward 1.*
= 4 across, **3 down**, looking **down**
:::

## Same steps, other order

*forward 1, turn right, forward 3* or *turn right, forward 1, forward 3*? The same words. Different town!

::: Try both
? Start at the bottom left, looking up.
= First: 1 up, 3 across. Second: 4 across, still at the bottom
:::

## Cut a long trip into pieces

*Post office → school → Mrs Kelly → home.* Don't plan everything at once. Do the first piece. Test it. Then the next one. That's how big programs are made, too.

## A program for a friend

Hide a treasure in the classroom or in the garden. Write the way from the door with *forward (steps), turn left, turn right*. No pointing! Give it to a friend. If she ends up in front of the bin, look together: where was the first wrong step? Are her steps longer than yours?
