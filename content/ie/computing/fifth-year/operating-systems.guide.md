## A small hospital with one doctor

In a health centre one doctor is on duty. Seven people sit in the waiting room, the phone rings, and somebody faints. In which order does she work? An operating system answers this kind of question thousands of times a second. The doctor is the processor, the patients are the processes, and the person at the desk who decides is the **scheduler**.

(The Leaving Certificate asks you to know what an operating system is for and how hardware and software work together. Scheduling and paging, the main part of this page, go deeper than that.)

## Five ways of being fair

| Method | Rule | Good | Bad |
| first come, first served | in order of arrival | simple | one long job holds up everybody |
| shortest job first | the quickest one first | short waits on average | long jobs may wait for ever |
| shortest remaining time | as above, but a newcomer may interrupt | even shorter waits | the same danger |
| round robin | each gets a small slice, then the next | everybody gets a turn soon | much changing over |
| multi-level feedback | several queues, important ones first | adapts itself | complicated |

::: How long do they wait?
? Three jobs arrive at once: A needs 9, B needs 2, C needs 4 units.
First come, first served, in the order A, B, C: A waits 0, B waits 9, C waits 11
total 20, so on average about 6.7
Shortest first, B, C, A: B waits 0, C waits 2, A waits 6
total 8, on average about 2.7
= The same work, but less than half the waiting.
:::

With round robin and a slice of 2 the order is A B C A C A A A. (B has finished after its first turn, C after its second.) A finishes last, at 15. But everyone has *begun* after 4 units. For somebody who is sitting in front of a screen this feels quickest.

## Interrupts: someone faints

A key is pressed, the printer has run out of paper, a disk has finished reading. These events send an **interrupt**.

!flow The CPU finishes the current instruction ; It looks: is there an interrupt that is more important than my work? ; It puts the contents of its registers on a stack ; The ISR deals with the event

Afterwards the registers are fetched back and the old work goes on, as if nothing had happened. The *ISR* (interrupt service routine) is the piece of program that is responsible for just this event.

Two details that are asked again and again. The CPU does **not** break off in the middle of an instruction. And an ISR can itself be interrupted by something more important. That is why a *stack* is used: what was put aside last comes back first.

## Not enough beds: memory

The programs together need more RAM than there is, and they do not fit neatly beside each other.

- **Paging:** everything is cut into blocks of *equal* size. Pages may lie anywhere in RAM, and a table notes where.
- **Segmentation:** it is cut where the program has its natural borders: here a function, there the data. The parts differ in size.

A way to remember it: *pages* of a book are all equally large, *chapters* are not.

**Virtual memory** moves pages that nobody has used for a while to the SSD. If the program needs one again, it is brought back. If RAM is far too small, the computer does nothing but move pages. That is **thrashing**. The cure is to close programs or to buy more RAM.

## Not every operating system is the same

| Type | Where |
| multi-tasking | your laptop |
| multi-user | the school server, on which 200 people work at once |
| real-time | an airbag, a pacemaker: the answer must come *in time*, every time |
| embedded | a washing machine, a ticket machine |
| distributed | many computers that behave like one |

*Real-time* does not mean “very fast”. It means **guaranteed**. An airbag that opens in 20 milliseconds on average, but now and then in 200, is useless.

## A computer inside a computer

A **virtual machine** is a program that behaves like a complete computer. So you can run Linux in a window on a Windows laptop. You can also open a suspicious file there and then throw the whole “computer” away. In data centres one real machine carries dozens of virtual ones, and that saves space and electricity.

## Watch it

Open the task manager while a film is playing, a download is running and a document is open. How many processes do you see? Usually more than a hundred, for eight cores or so. Most of them are asleep and are waiting for an interrupt.

## Check yourself

1. Jobs of 5, 1 and 3 units arrive together. What is the total waiting time with shortest job first?
2. Why does the CPU store its registers before the ISR begins?
3. Which scheduling method can cause a job never to have its turn?

*Answers: 1. 0 + 1 + 4 = 5. 2. So that it can go on later exactly where it stopped. 3. Shortest job first (and shortest remaining time), if short jobs keep arriving.*
