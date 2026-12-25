## One instruction, please

What is the smallest thing that a CPU can do? Fetch a number. Add two. Put one back. That is about all. Everything else, every film and every game, is made up of thousands of millions of these.

It always does the same three things:

!cycle Fetch: get the next instruction from RAM ; Decode: what does it mean? ; Execute: do it

::: Be the CPU
? In memory: *1 load place 8. 2 add place 9. 3 store in place 10. 4 stop.* Place 8 holds 15 and place 9 holds 27. What happens?
= Fetch 1: 15 goes into the arithmetic unit. Fetch 2: 15 + 27 = 42. Fetch 3: 42 goes to place 10. Fetch 4: finished. It went round the circle four times for one single sum
:::

Notice that the instructions and the numbers lie in the **same** memory. A computer that is given other instructions is another machine. That is what makes it different from a toaster.

## Who is who inside

| Part | Job |
| control unit | says who does what, and when |
| ALU | adds, compares, AND and OR |
| registers | a handful of places, right in the CPU |
| cache | a small, very fast store next to it |
| clock | gives the beat |

## Why does it need so many kinds of memory?

Imagine that a register took one second. Then it would be like this:

| Memory | In reality, about | If a register took 1 second |
| register | 0.3 ns | 1 second |
| cache | 1 ns | 3 seconds |
| RAM | 100 ns | 5 to 6 minutes |
| SSD | 0.1 ms | 4 days |
| hard disk | 10 ms | a year |

::: Why cache?
? The CPU needs the same 50 numbers a thousand times. What happens with cache and without?
= Without: a walk of five minutes each time. With: the first time the long walk, and after that they lie right beside it
:::

So why not make everything out of the fastest kind? It would cost as much as a house, and get as hot as an oven.

## What makes it faster?

- **Clock speed**: more beats a second.
- **Cores**: more cooks in the kitchen.
- **Cache**: fewer long walks.

::: Two cores, twice as fast?
? One person needs 9 minutes for the dishes. Two need 4.5. One hen needs 21 days for an egg. How long do two hens need for one egg?
= Still 21 days. Some work can be shared, and some has to happen one step after another
? 60% of a program can be shared by two cores. Alone it takes 100 seconds. And now?
= 40 seconds stay as they are, and 60 are halved: 40 + 30 = 70 seconds
:::

## Volatile or not?

**RAM** is volatile: no power, no memory. **ROM** is not; in it stands the very first program, which wakes up the computer. **Storage** is not volatile either.

::: When the storage plays RAM
? The RAM is full. The operating system puts some of it on the SSD. What do you notice?
= It gets slow, because minutes have turned into days. More RAM helps here, and a faster CPU hardly does
:::

## The sum behind an upgrade

::: Which advice is right?
? An old laptop: 4 GB of RAM, a hard disk, a good CPU. It needs three minutes to start and stutters with six tabs. There is money for one thing.
= An SSD makes the start fast, more RAM cures the stutter. A new CPU would do nothing for either. First look at what is full, then buy
:::

Every device that you go on using for two more years is also one that need not be dug out of the ground, built and shipped.

## At home

Open the task manager (Windows) or activity monitor (Mac), and then a few programs. Watch the four lines: CPU, memory, disk, network. Which one hits the ceiling first? That is the bottleneck, and nothing else is worth paying for.

## Try it yourself

Play a CPU with three friends: one is the control unit, one the ALU, one the RAM with ten numbered envelopes, one the clock who claps. Work out (6 + 9) − 4. How many claps does it take? What slows you down most?
