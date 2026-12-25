## The dishwashers of a big wedding

Three hundred plates have to be washed, dried and put away. If one person does all three steps for each plate before touching the next, it takes for ever. If three people stand in a row, the first is already washing plate 3 while the second dries plate 2 and the third puts away plate 1. Nobody works faster than before. Still, almost three times as much gets done.

In a processor this is called **pipelining**.

!cells noidx fetch: 1* 2* 3* 4* _ _ / decode: _ 1~ 2~ 3~ 4~ _ / execute: _ _ 1 2 3 4 | Four instructions in 6 steps and not in 12.

::: Count the steps
? 10 instructions, 3 stages
without a pipeline: 10 × 3 = 30
with it: the first needs 3, then one more is finished in each step, so 3 + 9 = 12
= 12 steps in place of 30
:::

It has one weak point: the **branch**. After *if* the processor does not yet know which way it goes, but the next plates are already in the water. If it guessed wrongly, it has to throw them out and begin again. That is a *pipeline flush*. Modern processors guess very cleverly and are right well over nine times in ten.

## Registers and buses

For the Leaving Certificate you need the main parts: ALU, registers, program counter, memory. Here is the complete set.

| Register | Holds |
| PC | the address of the next instruction |
| MAR | the address that is being used |
| MDR | what comes from there or goes there |
| CIR | the instruction that is being carried out now |
| ACC | the result of the calculation |

Three **buses** join the CPU to the memory:

- the **address bus** says *where*. It goes one way, from the CPU to the memory.
- the **data bus** carries *what*, in both directions.
- the **control bus** says *what to do*: read or write, and when.

The width of the address bus decides how much memory can be reached. With 32 wires there are 2 to the power 32 addresses, about 4 GB. That was the reason why old computers could not use more RAM, however much you put in.

## Few simple words or many clever ones?

| | RISC | CISC |
| Instructions | few, simple, all about equally long | many, some very powerful |
| One multiplication from memory | several lines: load, load, multiply, store | a single line |
| Program length | longer, needs more RAM | shorter |
| Hardware | simpler, less heat, good for pipelining | more complicated |
| Found in | phones, tablets, newer Macs (ARM) | most Windows PCs (x86) |

Neither is simply “better”. In a phone the battery decides. In a game console other things do.

## One corridor or two?

In the **von Neumann** architecture instructions and data share one memory and one path. That is flexible, but sometimes one has to wait for the other. In the **Harvard** architecture each has its own memory and its own path, so both can be fetched at the same time. You find it in small controllers, such as those in a toy, a car or on an Arduino board, where the program never changes.

Real processors take the best of both. Inside they have separate caches for instructions and data, outside one shared RAM.

## Many hands: cores and GPUs

A **CPU** has a few strong cores. A **GPU** has thousands of weak ones that all do the same thing at once with different data. It was built for pictures, where a million dots have to be treated alike. By chance *machine learning* needs just the same: enormous tables of numbers, multiplied and added. That is why there is such a fight for graphics chips today.

::: Which one gets the job?
? CPU or GPU?
Make 8 million pixels a little brighter: GPU, the same for all.
Work out a tax return in which each line depends on the one before: CPU.
Train a program to recognise birds: GPU.
Run an operating system with its constant decisions: CPU.
= Same work on much data: GPU. Different steps in a row: CPU.
:::

## Why does the clock not get faster?

From 1980 to about 2004 the clock speed rose nearly a thousandfold. Since then it has hardly moved. The chips would simply get too hot. So the makers build more cores, larger caches and special parts, for video, for encryption, for AI. For programmers this means: a program that uses only one core is hardly quicker today than ten years ago.

And however many cores there are, the part that cannot be divided remains. If a tenth of the work has to be done in order, even a thousand cores make it at most ten times as fast.

## Check yourself

1. 6 instructions run through a pipeline with 4 stages, without a flush. How many steps?
2. Which bus works in one direction only?
3. Why do RISC processors suit pipelining?

*Answers: 1. 4 + 5 = 9. 2. The address bus. 3. The instructions are simple and take equally long, so no stage has to wait for another.*
