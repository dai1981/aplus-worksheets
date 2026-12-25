## Four registers and one sum

You know fetch, decode, execute. Now we look at **what is where** while it happens. In the CPU there are a few tiny places with clumsy names. As soon as you know what the letters say, they are easy.

| Register | In words | Holds |
| PC | program counter | the **address** of the next instruction |
| MAR | memory address register | the address that is being looked up now |
| MDR | memory data register | the **thing** that was found there |
| ACC | accumulator | the result of the last sum |

A is for address, D is for data. If you remember only that, you have the half that everybody mixes up.

## Slow motion

The memory looks like this:

| Address | Content |
| 0 | LOAD 5 |
| 1 | ADD 6 |
| 2 | STORE 7 |
| 5 | 12 |
| 6 | 30 |
| 7 | (empty) |

| Step | PC | MAR | MDR | ACC |
| fetch 0 | 0 → 1 | 0 | LOAD 5 | ? |
| execute | 1 | 5 | 12 | 12 |
| fetch 1 | 1 → 2 | 1 | ADD 6 | 12 |
| execute | 2 | 6 | 30 | 42 |
| fetch 2 | 2 → 3 | 2 | STORE 7 | 42 |
| execute | 3 | 7 | 42 | 42 |

::: Follow it with your finger
? Why does the PC go on to 1 **before** LOAD 5 has been carried out?
= So that it already points to the next one. The CPU has fetched its copy and does not need the address any more
? What stands in address 7 at the end?
= 42
? What would happen if address 6 did not hold 30 but the instruction *STOP*?
= The CPU would try to add it as a number. Memory does not know what is an instruction and what is data. This is **von Neumann architecture**: both lie in the same memory
:::

## The three that work

- **CU**, control unit: decodes and gives the orders.
- **ALU**: arithmetic, comparisons, AND, OR, NOT.
- **Cache**: keeps near what will be needed again.

## Performance is not one number

::: Reckon
? CPU A: 4 GHz, 2 cores. CPU B: 3 GHz, 8 cores. A game uses only one core. A film is being cut on all cores.
= Game: A (4 against 3). Film: B, in theory 24 against 8 thousand million beats
? Do 8 cores make everything 8 times faster?
= Only if the work can be shared, and the cores do not wait for each other
:::

**Cache** often brings more than clock speed. If 9 out of 10 numbers are found in the cache (2 ns) and one comes from the RAM (100 ns), then ten take 9 × 2 + 100 = 118 ns. Without cache it is 1000 ns.

::: One more hit
? What if 95 out of 100 are found?
= 95 × 2 + 5 × 100 = 690 ns for a hundred, or 6.9 each instead of 11.8. A small step for the cache, a big one for the speed
:::

## Embedded: one job, for years

In a heart pacemaker, a milking robot or a traffic light sits a computer that does only one thing. It is small, cheap, saves power, and has its program in ROM or flash.

::: Embedded or not?
? *A dishwasher. A laptop. The box that measures the river. A phone.*
= Yes. No. Yes. No: it can run any program at all
? Why does the river box not simply get a laptop?
= A battery must last for months, it stands in the rain, it costs little, and there is nobody to press "update later"
:::

## At home

Go through the kitchen and the garage and count the embedded systems. For each: which input, which output, what would happen if the program had a mistake? For the toaster it is burnt bread. For brakes it is something else. Whoever writes such programs tests very differently.

## Try it yourself

Do the slow-motion table for *LOAD 5, SUBTRACT 6, STORE 5* with 50 in address 5 and 8 in address 6. What is the ACC at the end, and what has happened to the 50? *(42, and it has been overwritten.)*
