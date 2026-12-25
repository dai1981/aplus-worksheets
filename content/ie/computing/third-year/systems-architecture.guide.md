## A program that lies next to the data

The first electronic computers were programmed by plugging in cables. For a new task you spent days pulling them out again. In 1945 John von Neumann described another plan: store the **instructions** in the same memory as the **data**, both as numbers. For a new task you only load new numbers. Every phone and laptop is still built on this idea.

It has a consequence. The CPU needs to know *where* in memory it is. For this it has a few tiny stores of its own, the **registers**.

| Register | Holds | Say to yourself |
| PC, program counter | the address of the *next* instruction | the finger on the line |
| MAR, memory address register | the address being used *now* | which box? |
| MDR, memory data register | what has come out of that box or will go in | what was in it? |
| ACC, accumulator | the result so far | the running total |

Two of them hold addresses, two hold contents. If you know that, you will not mix up MAR and MDR.

And the parts that work: the **CU** (control unit) decodes and gives the orders. The **ALU** calculates and compares. The **cache** keeps what was used lately close at hand.

## Watch it run

Let the memory look like this. The boxes 0 to 2 hold a program, the boxes 6 and 7 data.

| Address | Contents |
| 0 | LOAD 6 |
| 1 | ADD 7 |
| 2 | STORE 7 |
| 6 | 15 |
| 7 | 4 |

::: The first two instructions, step by step
? What stands in the registers?
Fetch: PC is 0, so MAR = 0. The PC moves on to 1. MDR = “LOAD 6”.
Decode: the CU sees that the number in box 6 is wanted.
Execute: MAR = 6, MDR = 15, and ACC = 15.
Fetch: MAR = 1, the PC moves on to 2, MDR = “ADD 7”.
Decode, execute: MAR = 7, MDR = 4, the ALU adds, ACC = 19.
= After STORE 7 the 19 lies in box 7, and the 4 that was there is gone.
:::

Notice that the PC moves on *early*, before the instruction is carried out. Then it is ready for the next round, and a jump can still overwrite it.

What would happen if the PC came to box 6 by mistake? The CPU would take the number 15 for an instruction. To the hardware both are only bits. Some attacks make use of just that.

## Three numbers in the advertisement

**Clock speed.** 3 GHz are three thousand million ticks in a second. More ticks, more steps, and also more heat. That is why the figure has hardly grown for twenty years.

**Cores.** As it could not go faster, the makers put several CPUs on one chip. Eight cores can do eight things at once. One long calculation in which each step needs the result of the one before still goes through a single core.

**Cache.** Fetching from RAM costs perhaps a hundred ticks or more. If the value is still in the cache, it takes only a few. A larger cache means less waiting.

::: Compare two
? A: 2 cores at 4 GHz. B: 8 cores at 3 GHz. Which is better?
One old game that uses only one core: A.
Changing a film, where each core can take its own scene: B.
= It depends on the work. “B, because 24 is more than 8” is not an answer.
:::

## Where there is no screen

An **embedded system** is a computer hidden inside another thing, with one task: in a boiler, a pacemaker, a traffic light, a milking robot. It is small, cheap, saves power and starts at once. Its program lies in ROM. The other side: you can seldom extend it, and updates are often forgotten. Many doorbells and cameras are easy to attack for that reason.

A robot in a milking parlour shows it well. **Input:** the tag on the cow’s collar, a laser that finds the udder. **Process:** is it her turn yet? **Output:** open the gate or keep it shut.

## What goes wrong in answers

- “The MAR holds the data.” No: **A** is for *address*.
- “RAM is part of the CPU.” No, but the cache is.
- “Twice the cores, twice as fast.” Only if the work can be divided.
- “GHz is how much it can store.” It counts ticks per second.

## Check yourself

1. The PC holds 8. Which address goes into the MAR next, and what does the PC hold after that?
2. Which part decides whether 17 is greater than 12?
3. Name two reasons for using an embedded system in a washing machine and not a laptop.

*Answers: 1. 8, then the PC holds 9. 2. The ALU. 3. For example: cheaper, smaller, uses less power, starts at once.*
