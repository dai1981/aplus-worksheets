## One line of code, seen through a microscope

`total = total + price`

| Step | PC | MAR | MDR | CIR | ACC |
| start | 20 | | | | 0 |
| address out | 20 | 20 | | | 0 |
| fetch | 21 | 20 | LDA 50 | | 0 |
| to the CIR | 21 | 20 | LDA 50 | LDA 50 | 0 |
| execute | 21 | 50 | 35 | LDA 50 | 35 |
| next: ADD 51 … | 22 | 51 | 7 | ADD 51 | 42 |

::: What is the CIR for?
? The instruction is already in the MDR.
= The MDR is needed straight away for the *data*. So the instruction moves to the **current instruction register**, where it is split into **opcode** (LDA) and **operand** (50)
:::

## Buses: who may travel in which direction?

!draw 440 170 ; r 20 40 110 100 L+K 6 ; r 310 40 110 100 Y+K 6 ; t 75 96 "CPU" 18 ; t 365 96 "memory" 17 ; > 132,60 306,60 B ; > 220,92 306,92 G ; > 220,92 134,92 G ; > 220,124 306,124 R ; > 220,124 134,124 R ; t 220 52 "address bus" 13 ; t 220 84 "data bus" 13 ; t 220 116 "control bus" 13 | Only the address bus is a one-way street

::: How much can be addressed?
? An address bus with 16 lines. And with 1 more?
2 to the power of 16 is 65,536
= 65,536 addresses, and one line more doubles it. A wider *data bus*, on the other hand, brings more per journey
:::

## Pipelining: a launderette

Wash 1 h, dry 1 h, iron 1 h. Four loads one after another: 12 h. But while the first is drying, you can already wash the second!

| Hour | 1 | 2 | 3 | 4 | 5 | 6 |
| fetch | A | B | C | D | | |
| decode | | A | B | C | D | |
| execute | | | A | B | C | D |

::: Calculate
? n instructions, 3 stages, one tick each. Without and with a pipeline?
Without: 3n. With: n + 2
4 instructions: 12 against 6. 1,000 instructions: 3,000 against 1,002
= Nearly three times as fast. A single instruction isn’t any faster, though!
:::

**When it goes wrong.** B is "If the ACC is 0, jump to 90". C and D are already in the pipe, and they are the wrong ones. Out with them: **flush**. That is why processors guess (*branch prediction*).

::: And here?
? A: `x = y + z`, B: `w = x * 2`
= B needs x before A has finished. This is a *data hazard*; the pipe has to wait, or something else is put in between
:::

## CISC and RISC, with the same job

*Multiply what is in addresses 1 and 2*

```text
CISC                RISC
MULT 1, 2           LDA r1, 1
                    LDA r2, 2
                    PROD r1, r2
                    STO 1, r1
```

| | CISC | RISC |
| instructions | many, complicated | few, simple |
| ticks per instruction | several | one (as a rule) |
| program | shorter, less RAM | longer, more RAM |
| hardware | more transistors | fewer: cooler, cheaper |
| compiler | has less to do | has more to do |
| pipelining | hard | easy |
| found in | many PCs (x86) | phones, and by now many laptops (ARM) |

ARM came from **Cambridge**. In 1985 a small team at Acorn, led by Sophie Wilson and Steve Furber, designed a processor so economical that, the story goes, the first one was still running although its power supply hadn’t been connected at all: the leakage from other parts was enough. Today there are ARM cores in nearly every phone in the world.

::: Why RISC in a phone?
= Fewer transistors → less power → the battery lasts longer and it stays cooler, without a fan
:::

## GPU: ten thousand small wheelbarrows

A CPU is a few lorries that can carry *anything*. A GPU is thousands of wheelbarrows which all do *the same* at the same time (**SIMD**: single instruction, multiple data).

::: GPU or CPU?
? a) make 2 million pixels lighter b) sort out what a user has clicked on c) train a neural network d) crack passwords by trying them out e) recalculate a tax form line by line
= GPU: a, c, d (the same sum for masses of data). CPU: b, e (many decisions, one after another)
:::

## Von Neumann, Harvard, and today

- **Von Neumann**: one memory, one road for instructions and data. Simple and cheap, but everything has to go through this one road (*bottleneck*).
- **Harvard**: two memories, two roads. Fetch an instruction and data at the same time. In embedded systems and signal processors.
- **Contemporary**: outside von Neumann, inside a *split cache*, one for instructions and one for data. The best of both.

::: Why does Harvard suit a washing machine?
= The program never changes, so it can lie in its own read-only memory; data and program can have different word lengths; nothing can overwrite the program
:::

## Input, output, storage: choose with reasons

::: 4 marks
? *A nature reserve wants to photograph otters at night for three months, without mains power. Recommend storage.*
= Flash (SD card): no moving parts, so silent (otters!), little power, sturdy in damp and cold. Capacity: with 200 pictures of 6 MB a day, 90 days need 108 GB, so 128 GB
200 × 6 × 90 = 108,000
:::
