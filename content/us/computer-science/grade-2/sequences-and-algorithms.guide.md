## Your robot can turn now

In first grade each arrow moved the robot one square. The new robot is different. It has a **front**, like you. It can only do three things:

| Command | What happens? |
| **forward 2** | it goes 2 squares the way it is looking |
| **turn right** | it stays on its square and turns to *its* right |
| **turn left** | it stays on its square and turns to *its* left |

Say it out loud: *A turn is not a step!*

!robot 5 4 1,4,U F2 TR F3 goal=4,2 | forward 2, turn right, forward 3

## Become the robot

Left and right are easy when the robot looks up. They get hard when it looks **down**. Try it: put this page on the floor and stand on it, looking the way the robot looks. Which hand is on the outside?

| Robot looks | after turn right it looks | after turn left it looks |
| up | right | left |
| right | down | up |
| down | left | right |
| left | up | down |

Read the middle column: up → right → down → left → up. It goes around like the **hands of a clock**.

::: Three turns
? The robot looks up. It turns right three times. Where does it look?
up → right → down → left
= Left. It could have turned left just once!
:::

## Keep a notebook

Do not try to do it all in your head. Write down two things after each command: *where* and *which way*.

!robot 5 5 2,5,U F3 TR F2 TR F1 goal=4,3 | forward 3, turn right, forward 2, turn right, forward 1

::: Fill in the notebook
? The robot starts in the bottom row and looks up. Follow the program in the picture.
forward 3: three squares up, looks up
turn right: same square, looks right
forward 2: two squares to the right, looks right
turn right: same square, looks *down*
forward 1: one square down
= It ends 2 squares up and 2 to the right of the start.
:::

## Write one yourself

**Cut the way into straight lines.** At each corner there is a turn. A way with 2 corners has 3 "forward" and 2 turns.

::: From the way to the program
? The robot looks right. The way goes 3 squares to the right, then 2 squares up. Which program?
First line: forward 3. Corner: it looks right and must look up. That is turn *left*.
= forward 3, turn left, forward 2
:::

## Exact words

In real life we say, "Go over there a bit." A program must be exact. What is wrong here?

- "Forward." *(How many?)*
- "Turn." *(Which way?)*
- "Forward 2, forward right 1." *(It must turn first.)*

And order matters. Compare *forward 1, turn right, forward 2* with *turn right, forward 1, forward 2*. The same words, but do they end in the same place? Draw both!

*(The first ends 1 up and 2 right. The second ends 3 right.)*

## Big jobs in small parts

"Build a snowman" is too big for one step. Break it down:

- Make the body: roll a big ball, roll a middle ball, put it on top.
- Make the head: roll a small ball, put it on top.
- Dress it: hat, scarf, carrot.

Now each part is easy, and three children can work at once. Programmers do the same with a game of a thousand steps.

## Challenge

Can the robot walk around a square and come home? Fill in: forward 2, turn right, forward 2, turn right, …

You will need 4 times "forward 2" and 4 times "turn right." Then it stands exactly as before. In the next unit you will learn to say this in *one* line!
