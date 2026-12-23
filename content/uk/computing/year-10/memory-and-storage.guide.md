## Two words that are often muddled

*Memory* is where the computer **works**. *Storage* is where it **keeps** things. After a power cut the first is empty, and the second isn’t.

::: What was lost?
? Kai has been writing for an hour without saving. The plug comes out.
= The text was in RAM: gone. Programs that "save automatically" write a copy to storage every few seconds
:::

## Why do we need both?

> **Primary storage** can be reached directly by the CPU, and is quick. But it is small, dear, and RAM is volatile. **Secondary storage** is non-volatile, large and cheap, but slow.

That’s two times two marks: learn it so well that you can say it in your sleep.

## RAM and ROM, in one sentence each

- **RAM** holds the programs, data and parts of the operating system that are *in use now*. Volatile. Can be read and written.
- **ROM** holds the start-up instructions (BIOS). Non-volatile. Read only.

::: And in a washing machine?
? It has no hard disk. Where is the program "Wool 30°"? And where how many minutes are left?
= In the ROM (or flash). In the RAM
:::

## Virtual memory, step by step

1. RAM is nearly full.
2. The operating system picks out parts not needed at the moment.
3. It moves them to an area on the disk: the virtual memory.
4. Space is free in RAM.
5. If the part is needed again, it is fetched back, and something else moves out.

::: What happens if this never stops?
= The computer is busier with moving than with working. This is called *disk thrashing*. What helps is more RAM, or closing programs
:::

## Three technologies: how do you store a 1?

!draw 450 170 ; o 75 70 55 S+K ; o 75 70 40 W+K ; o 75 70 25 S+K ; o 75 70 8 K+K ; - 140,18 100,50 R 5 ; o 225 70 55 L+K ; o 225 70 38 W+B ; o 225 70 12 Y+K ; - 260,130 245,92 R 3 ; r 320 25 110 90 G+K 6 ; r 332 38 24 28 K+K 0 ; r 363 38 24 28 K+K 0 ; r 394 38 24 28 K+K 0 ; r 332 76 24 28 K+K 0 ; r 363 76 24 28 K+K 0 ; r 394 76 24 28 K+K 0 ; t 75 152 "magnetic" 14 ; t 225 152 "optical" 14 ; t 375 152 "solid state" 14 | An arm over a spinning disk, a laser under a disc, and chips without any moving part

| | Magnetic | Optical | Solid state |
| a 1 and a 0 | direction of tiny magnets | pits and flat places reflecting a laser | electric charge caught in a cell |
| examples | hard disk, tape | CD, DVD, Blu-ray | SSD, USB stick, SD card |
| good | very large, cheap per GB | cheap, light, can be posted | fast, quiet, survives knocks |
| bad | moving parts: hates being dropped | small, scratches, slow | dearer per GB; cells wear out |

## The six Cs? No, the six characteristics

**Capacity, speed, portability, durability, reliability, cost.** In the exam: never just name them, but tie them to the *situation*.

::: Choose, with two reasons
? a) A camera on a mountain bike helmet. b) A TV station keeps 30 years of programmes. c) A band gives away 200 copies of its demo at a fair. d) A laptop for a student.
= a) SD card: no moving parts, so jolts don’t matter; tiny and light. b) magnetic tape: enormous capacity at the lowest price per TB; nobody minds that it is slow. c) CDs: pennies each, or a download code. d) SSD: starts quickly, robust when carried about
:::

::: Two answers, one point
? *"An SSD is better, because it is faster."* What is missing?
= Faster than **what**, and what good is that **here**? "An SSD has faster access than a hard disk, so the laptop starts up more quickly between lessons"
:::

## How much fits?

::: Holiday
? How many photos of 5 MB fit on a 64 GB card? And videos of 200 MB per minute?
64 GB = 64,000 MB
64,000 ÷ 5 = 12,800
64,000 ÷ 200 = 320
= 12,800 photos or 320 minutes
:::

::: Fill in a plan
? A school has 900 pupils, each gets 2 GB. What does it need at least?
900 × 2 = 1,800 GB
= 1.8 TB. In practice twice that, and a backup elsewhere
:::

The **cloud** is not a fourth technology. It is somebody else’s hard disks and SSDs, in a hall that you reach over the internet.
