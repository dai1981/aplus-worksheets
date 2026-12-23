## One memory for everything

Early computers were rebuilt with cables for each new task. Around 1945 John von Neumann described another idea: **the program itself is stored in memory, just like the data.** To the machine an instruction is only a number. Change the numbers, and the same computer plays chess instead of calculating wages. Your laptop still works in this way.

## The registers, with their jobs

| Register | Full name | Holds | Address or data? |
| **PC** | program counter | where the *next* instruction is | address |
| **MAR** | memory address register | which place in memory is being asked for *now* | address |
| **MDR** | memory data register | what has just come from there or goes there | data or instruction |
| **ACC** | accumulator | the result of the ALU | data |

*To remember:* M**A**R – **a**ddress. M**D**R – **d**ata. Think of a library: the MAR is the slip with the shelf number, and the MDR is the book that is brought to you.

## One round, very slowly

Memory: at address 0 there is "LOAD 6", at 1 "ADD 7", at 6 the number 40, at 7 the number 2.

**Fetch**

1. PC (0) → MAR
2. PC becomes 1
3. Memory at 0 → MDR: "LOAD 6"

**Decode**

4. The control unit takes it apart: *what?* LOAD. *Where?* 6.

**Execute**

5. 6 → MAR
6. Memory at 6 → MDR: 40
7. MDR → ACC: 40

::: The next round
? What do PC, MAR, MDR, and ACC hold when "ADD 7" has been carried out?
Fetch: MAR = 1, PC = 2, MDR = "ADD 7". Execute: MAR = 7, MDR = 2, and the ALU calculates 40 + 2.
= PC 2, MAR 7, MDR 2, ACC 42
:::

**Why is the PC increased already at the beginning?** So that it is ready for the next round. If the instruction is a *jump* (a loop or an if!), it simply writes a different address into the PC. That is all there is to a loop, seen from inside.

## The three roads

!draw 364 170 ; r 6 20 76 130 #eaf4ec+G 8 ; t 44 90 "CPU" 16 ; r 282 20 76 130 #cfe8fb+B 8 ; t 320 90 "Memory" 15 ; > 84,48 280,48 O ; t 182 38 "address bus" 14 ; <> 84,92 280,92 G ; t 182 82 "data bus" 14 ; <> 84,136 280,136 B ; t 182 126 "control bus" 14 | Between CPU and memory run three buses.

- **Address bus:** "Which place?" – only from the CPU to memory
- **Data bus:** the contents – in both directions
- **Control bus:** "Read!" or "Write!"

::: How much memory can be reached?
? An address bus has 32 lines. How many addresses are there?
2^32 = 4,294,967,296
= about 4 billion bytes: 4 GB. That is the reason why old 32-bit computers could not use more.
:::

## Clock, cores, cache: calculate and argue

**Clock speed:** 3.2 GHz = 3,200 MHz = 3.2 billion ticks per second. One tick takes about 0.31 nanoseconds (1 ÷ 3.2). In this time light travels only about 9 centimeters! That is one reason why chips have to be tiny.

::: Which one is faster?
? CPU A: 4.0 GHz, 2 cores. CPU B: 3.0 GHz, 8 cores. (a) an old game that uses only one core (b) rendering a film, where each picture can be done separately
A: 2 × 4 = 8, B: 8 × 3 = 24 billion ticks altogether
= (a) A (b) B
:::

**Why do twice as many cores not double the speed?** A part of the work can never be split up. Suppose of 100 seconds 20 must be done one after the other.

| Cores | Time |
| 1 | 20 + 80 = 100 s |
| 2 | 20 + 40 = 60 s |
| 4 | 20 + 20 = 40 s |
| 80 | 20 + 1 = 21 s |

You never get below 20 seconds, no matter how many cores you buy. *(This is known as Amdahl's law.)*

**Cache:** the CPU first looks into the cache. If the data is there: a *hit*, a few ticks. If not: a *miss*, some hundred ticks from RAM. Programs often use the same data again and again. So even a small cache catches more than 90%.

## Why not just raise the clock?

Around 2004 the race for more GHz came to a stop at 3 to 4 GHz. More ticks mean more heat, and a chip has by now more heat per square inch than a stove top. So the makers built *more* cores instead of faster ones. That changed programming: today you have to think about what can be done at the same time.

## Not only CPUs

- **GPU:** thousands of small, simple cores. Made for pictures, ideal for AI, since there the same calculation is done millions of times.
- **Embedded systems:** a small computer inside a machine: washing machine, elevator, pacemaker. It does *one* job, for years, often with a fixed program in ROM.

::: Embedded or not?
? Car brakes (ABS), laptop, microwave, game console, traffic light
= embedded: ABS, microwave, traffic light. The others can run any programs.
:::

**Play it with four people:** PC, MAR/MDR (the messenger), control unit, and ALU with a calculator. Put cards with instructions and numbers on the floor as memory. Do three rounds. After that you will never mix up the registers again.
