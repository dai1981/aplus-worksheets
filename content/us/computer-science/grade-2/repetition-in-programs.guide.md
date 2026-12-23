## Why write it ten times?

Imagine you must tell a friend to jump ten times. Do you say "jump, jump, jump, jump …"? No. You say, "Jump **ten times**." A computer understands that, too. It is called a **loop**.

```blocks
repeat 10
  jump
```

The orange block is like a mouth. What is *inside* the mouth gets repeated.

## Look at the mouth

```blocks
clap
repeat 3
  stamp
  nod
wave
```

What happens? Read from top to bottom.

1. clap (once, it is before the loop)
2. stamp, nod – stamp, nod – stamp, nod
3. wave (once, it is after the loop)

::: Count each one
? How many claps, stamps, nods, and waves are there?
Inside the loop: 3 times each. Outside: once.
= 1 clap, 3 stamps, 3 nods, 1 wave
:::

**In text** the word *end* closes the loop, and the lines inside are pushed to the right:

```text
repeat 3
    stamp
    nod
end
```

## Two inside? Multiply!

::: Two of the same
? repeat 4: hop, hop, spin. How many hops?
One round: 2 hops. Four rounds: 2 + 2 + 2 + 2 = 8.
= 4 × 2 = 8 hops, and 4 spins
:::

Not sure? Act it out and put down a bean for each hop.

## Find the pattern

To make a loop you must first see what comes back again and again. Draw a ring around it.

- red, blue, **red, blue, red, blue** → repeat 3: red, blue
- ↑ → ↑ → ↑ → ↑ → → repeat 4: ↑ →
- clap, clap, stamp, clap, clap, stamp → repeat 2: clap, clap, stamp

::: Make it short
? → → → → ↓ ↓. Write it with two loops.
First 4 times right. After that 2 times down.
= repeat 4: → and then repeat 2: ↓
:::

::: Not a loop
? ↑ → ↑ ↑ → →. Can you write it with *one* loop?
↑ → comes, then ↑ ↑. The pattern does not come back.
= No. Not everything has a pattern.
:::

## The square

Do you remember the robot that walked around a square? It did the same two things four times.

```blocks
repeat 4
  forward 2
  turn right
```

!robot 4 4 1,3,U F2 TR F2 TR F2 TR F2 goal=1,3 | Four sides, four corners, and home again.

What if you say *repeat 3*? One side is missing. What if you say *repeat 8*? It walks around twice.

## Loops all around you

- Climbing stairs: repeat 12: one step up.
- Knitting, braiding hair, swinging on a swing.
- Songs! The part that comes again is the *chorus*.
- The week: repeat: Monday, Tuesday … It never stops. That is a **forever** loop.

::: Make music
? Clap this: repeat 2: long, short, short. Then once: long. How many claps do you hear?
Loop: 2 × 3 = 6. After it 1.
= 7 claps
:::

## Watch out for these

- **Outside or inside?** If *wave* is inside, the sprite waves each time. If it is outside, only once.
- **Count the rounds**, not the lines.
- **One too few:** a fence with 4 fields has 5 posts. Draw it and count!

## Your turn

Make up a dance with one loop and one move at the end. Write it down with a mouth block. Can somebody dance it only by reading?
