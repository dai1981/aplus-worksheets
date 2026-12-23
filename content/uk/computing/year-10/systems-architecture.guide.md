## A kitchen with one very fast cook

She can do only tiny things: take one, put one, add, compare. But she does three thousand million of them a second. Everything your computer can do is made up of these.

## The registers: who holds what?

| Register | Holds | Think of |
| **PC** (program counter) | the *address* of the *next* instruction | a bookmark |
| **MAR** (memory address register) | the *address* that is wanted now | the note: "shelf 14" |
| **MDR** (memory data register) | the *data or instruction* that has just come (or is about to go) | the tray |
| **ACC** (accumulator) | the *result* of the calculation | the worktop |

::: Address or data?
? The two with an address: which are they?
= PC and MAR. In **MA**R there is an **A** for address, in M**D**R a **D** for data
:::

## One cycle in slow motion

Memory: address 4 holds *ADD 9*, address 9 holds *12*. PC = 4, ACC = 30.

**Fetch**

1. PC → MAR: the MAR has 4
2. PC goes up by one: 5
3. The contents of address 4 come into the MDR: *ADD 9*

**Decode**

4. The control unit reads: "Add what is at address 9"

**Execute**

5. 9 → MAR
6. The contents of address 9 come into the MDR: 12
7. The ALU works out 30 + 12, and the result goes into the ACC

::: What is where at the end?
= PC 5, MAR 9, MDR 12, ACC 42
:::

::: Now you
? Go on: address 5 holds *STORE 10*. What is in PC, MAR and MDR after this cycle, and what in memory?
Fetch: MAR 5, PC 6, MDR "STORE 10"
Execute: MAR 10, MDR 42, and off it goes
= PC 6, MAR 10, MDR 42, address 10: 42. The ACC keeps its 42
:::

A common mistake: raising the PC only at the end. It goes up **during the fetch**, already.

## Who was von Neumann?

A Hungarian in America, who in 1945 wrote down the idea: **instructions and data in the same memory, one after the other through the same CPU.** Before that you changed the "program" of a computer by moving hundreds of cables. *Now it was enough to load another one.*

::: What does "stored program" bring us?
= The same machine can do anything: you change the software, not the hardware
:::

## Performance: three factors, with a "but"

**Clock speed.** More cycles per second. *But:* it gets hot, and uses more power.

**Cores.** Several cycles at the same time. *But:* only if the program can be divided up.

**Cache.** What is often needed lies close at hand. *But:* small and dear.

::: Which one is quicker?
? A: 2 cores, 4 GHz. B: 8 cores, 2.5 GHz. a) an old game that uses only one core b) rendering a film, which can be split up
B in all: 8 × 2.5 = 20; A: 2 × 4 = 8
= a) A b) B. "It depends on the program" is a right answer, if you say *on what about it*
:::

::: How much is it, really?
? Of a program, half can be shared out and half cannot. It takes 10 s on one core. On two? On a thousand?
5 + 5 ÷ 2 = 7.5
5 + 5 ÷ 1,000 is about 5
= 7.5 s; and even with a thousand cores never less than 5 s. That is why nobody can simply say "double the cores, double the speed"
:::

## Computers that you don’t see

**Embedded systems**: a computer built into something bigger, with *one* job.

::: Which of these have one? And which don’t count?
? washing machine, laptop, traffic lights, smartphone, pacemaker, car brakes (ABS)
= washing machine, traffic lights, pacemaker, ABS. Laptop and smartphone are general-purpose computers
:::

::: Three typical properties
= Small and cheap; low power; the program is fixed in ROM or flash. And often it must react *at once*: brakes can’t say "please wait"
:::

In a modern car there may be a hundred of them. So a car breaker’s yard is also a graveyard of computers.
