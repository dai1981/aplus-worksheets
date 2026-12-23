## One doctor, five patients

There is only one doctor (the CPU), and in the waiting room there are P1 to P4. Who comes in first?

| | Arrives (ms) | Needs (ms) |
| P1 | 0 | 8 |
| P2 | 1 | 4 |
| P3 | 2 | 9 |
| P4 | 3 | 2 |

### First come, first served

P1 0–8, P2 8–12, P3 12–21, P4 21–23

::: How long does each one wait?
P1 0; P2: 8 − 1 = 7; P3: 12 − 2 = 10; P4: 21 − 3 = 18
0 + 7 + 10 + 18 = 35
35 ÷ 4 = 8.75
= 8.75 ms on average. P4 wanted only 2, and waited 18
:::

### Shortest job first (no interrupting)

P1 0–8, P4 8–10, P2 10–14, P3 14–23

::: Average?
0 + 5 + 9 + 12 = 26
26 ÷ 4 = 6.5
= 6.5 ms
:::

### Shortest remaining time (interrupting allowed)

P1 0–1, P2 1–3, P4 3–5 (needs 2; P2 also has 2 left: a tie), P2 5–7, P1 7–14, P3 14–23

::: Average waiting time
P1: 7 − 1 = 6; P2: 5 − 3 = 2; P3: 14 − 2 = 12; P4: 0
6 + 2 + 12 + 0 = 20
20 ÷ 4 = 5
= 5 ms, the best. (If P2 goes on first at the tie, the average is the same)
:::

### Round robin, slice of 4 ms

P1 0–4, P2 4–8, P3 8–12, P1 …

::: What is it good for, although the average isn’t the best?
= Nobody waits long for a *first* reaction: ideal for people at the keyboard. Slice too short → the computer is busy only with changing over. Too long → it turns into first come, first served
:::

::: Which one lets somebody starve?
? New short jobs keep on coming.
= Shortest job first and shortest remaining time: the long one never has its turn. **Multi-level feedback queues** solve this: several queues with different priority, and whoever waits too long moves up
:::

## Interrupts: a tap on the shoulder

1. A device sends an interrupt, which goes into a queue with **priorities**.
2. At the **end of each fetch–decode–execute cycle** the CPU looks there.
3. More important than what it is doing now? Then all registers are pushed onto a **stack**.
4. The address of the **interrupt service routine** (ISR) goes into the PC.
5. ISR runs.
6. Registers are popped off the stack, and it goes on as if nothing had happened.

::: Why a *stack*?
? An even more urgent interrupt comes during the ISR.
= Last put away, first brought back: just the order that is needed when interruptions are nested
:::

## Paging and segmentation

| | Paging | Segmentation |
| size | all equal, fixed | different |
| cut by | the hardware’s ruler | the sense: one function, one module |
| gaps | none *between*, but the last page is partly empty | gaps between that don’t fit anything |

::: What do the two have in common?
= Programs need not lie in one piece in memory; not everything has to be in at once; both use virtual memory
:::

::: A page table
? Pages of 4 KB. Page 0 → frame 5, page 1 → frame 2, page 2 → on disk. The program wants something from page 2.
= **Page fault**: the operating system fetches the page into a free frame (another may have to go out), corrects the table, and the instruction is repeated
:::

## Five types of operating system

::: Match
? a) an airbag b) a supermarket’s 40 servers, which look like *one* c) a mainframe with 300 people logged on d) your laptop with 12 open windows e) a microwave
= a) real-time b) distributed c) multi-user d) multi-tasking e) embedded
:::

**Real-time** doesn’t mean "fast", but *guaranteed in time*. An airbag that is usually quick is no good.

## BIOS, drivers, virtual machines

- **BIOS**: checks the hardware on switching on (POST), looks for the operating system and loads it.
- **Device driver**: written for *one* device *and* one operating system.
- **Virtual machine**: a computer made of software. Used to run an old program, to test malware in a cage, or for *intermediate code* such as Java bytecode, which runs on any device with a virtual machine.

::: What is the price of a virtual machine?
= Speed: every instruction goes through one more layer
:::
