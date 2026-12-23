## A postman with wheels

Today the robot brings the post. It has a letter for the house with the star. It must go round the pond, and stop at the star.

!robot 6 4 1,4,U R R U U R R goal=5,2 wall=2,3 | The grey block is a pond.

::: Read the program aloud
? What comes after the second *right*?
= up, up. Then right, right.
:::

## Plan it in bits

Six arrows are a lot for one head. So cut the way into **two short trips**. Plan the first. Test it. Then plan the second.

::: Cut it up
? The robot goes *right, right, up, up, right, right*. Where could you cut?
= After *right, right*, or after *up, up*. Any corner is a good place.
:::

When it works, put the bits together. Grown-up programmers do it in just the same way. They call it **decomposing**.

## Say what you see, before you press

::: Guess
? The robot starts at the bottom left. Program: *up, right, up, right.* Is its path a straight line, a square, or a staircase?
= A staircase! Draw it to check.
:::

::: Guess again
? *up, right, down, left.* Where does it stop?
= Where it began. It went round a small square.
:::

## There and back

The robot has gone *right, right, up*. Now it should come home the **same** way.

::: How?
? Go backwards through the list, and turn each arrow round.
up → down; right → left; right → left
= down, left, left
:::

## A robot that turns

Some robots, like a Bee-Bot, do not have an arrow for "go right". They have **turn right**. Then the robot only *turns on the spot*. It does not go anywhere until you press **forward**.

::: How many buttons?
? The robot looks up. It should go one square to the right. What do you press on a robot that turns?
= Two: turn right, forward.
:::

**Trick:** stand behind the robot, and look the way it looks. Its right is then your right.

## The shortest way

!robot 5 3 1,3,U U U R R R R D goal=5,2 | Seven arrows. That is a detour!

::: Make it shorter
? How few arrows do you need?
= Five: up, right, right, right, right.
:::

## Write it down

Before you press the buttons, lay your program out with **arrow cards** on the floor. Then you can see it, count it, and mend it. In the robot’s head you can’t see anything!

::: Which card is wrong?
? The robot should go 2 right and 2 up. Cards: *right, up, right, down.*
= The last one. It should be *up*.
:::

## Challenge for two

One of you puts three toys on the grid. The other must visit all of them. Can you do it with fewer arrows than your friend?
