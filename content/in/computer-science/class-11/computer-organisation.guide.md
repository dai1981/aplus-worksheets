## Follow a railway ticket through the machine

A clerk at the window types “Patna”. A key sends a signal: **input**. The processor compares the train’s free berths: **processing**. The number of free berths came from a disk far away and lies for the moment in the main memory: **storage**. A printer hums: **output**. Computer organisation is nothing but the study of how these four hang together. The unit has 10 marks in Class XI, and the questions are short. So precision counts.

## The plan of the building

!flow Input device ; Memory ; CPU: ALU, CU, registers ; Output device | Data and instructions first go to the main memory; the CPU fetches them from there

Three bundles of wires, the **system bus**, connect the parts.

| Bus | Carries | Direction |
| address bus | where in the memory? | from the CPU only |
| data bus | the values themselves | both ways |
| control bus | commands such as read and write | both ways |

If the address bus has 16 wires, the CPU can name 2¹⁶ = 65,536 places. With 32 wires there are about 4.3 billion. That is why old 32-bit PCs could not use more than 4 GB of RAM.

## The CPU has three departments

- The **ALU** calculates and compares.
- The **control unit** reads the instruction and tells the others what to do. It does not calculate itself.
- **Registers** are the smallest and quickest storage places of all. They hold what is needed in this very step.

A **microprocessor** is a CPU on a single chip. If memory and connections sit on the same chip as well, as in a washing machine, it is a **microcontroller**.

::: Who is meant?
? “It decides that the next instruction is an addition, but it leaves the adding to somebody else.” Which part is this?
Deciding and directing is not calculating.
= the control unit; the adding is done by the ALU
:::

## The pyramid of memories

| Memory | Speed | Keeps data without power? |
| registers | highest | no |
| cache | very high | no |
| RAM | high | no |
| SSD, hard disk | much lower | yes |
| DVD, magnetic tape | lowest | yes |

Further up a memory is quicker, smaller and costlier for each byte. **Primary memory** (RAM, ROM) can be reached by the CPU directly. **Secondary memory** cannot: its data must first be copied into the RAM.

Two sentences that sound alike and mean different things: “ROM is primary and non-volatile.” “An SSD is secondary and non-volatile.” The first can be reached directly, the second cannot.

**Cache** exists because programs repeat themselves. A loop uses the same ten instructions a thousand times. If they lie next to the CPU, it need not wait for the RAM each time.

## Units: a staircase with steps of 1024

| Unit | Is | As a power of 2 |
| 1 byte | 8 bits | 2³ bits |
| 1 KB | 1024 bytes | 2¹⁰ bytes |
| 1 MB | 1024 KB | 2²⁰ bytes |
| 1 GB | 1024 MB | 2³⁰ bytes |
| 1 TB | 1024 GB | 2⁴⁰ bytes |
| 1 PB | 1024 TB | 2⁵⁰ bytes |

A **nibble** is half a byte, four bits. Down the stairs you multiply, up the stairs you divide.

::: Two stairs at once
? How many MB are 5 TB?
From TB to GB: 5 × 1024 = 5120.
From GB to MB: 5120 × 1024 = 5,242,880.
= 5,242,880 MB
:::

::: Upwards
? A file has 734,003 bytes. Roughly how many KB is this?
Upwards one divides: 734,003 ÷ 1024.
An estimate with 1000 gives 734; dividing by 1024 gives a little less.
= about 717 KB
:::

Why does a new pen drive “of 32 GB” show only about 29.8 GB? The seller counts with 1000 for each step, the operating system with 1024. Nothing has been stolen.

::: Bits into bytes
? How many bytes are 2 KB and 80 bits?
2 × 1024 = 2048 bytes.
80 ÷ 8 = 10 bytes.
= 2058 bytes
:::

## Devices that sit between two chairs

A touch screen shows and feels: input and output. A headset has a microphone and earphones: both. A pen drive is written on and read, but it neither feels nor shows anything. It is storage. A barcode reader is input. A plotter is output. A modem sends and receives.

## Software belongs to it

Without software the building is empty. The syllabus continues with **system software** (operating system, drivers, language translators), **utility programs** and **application software**. Learn one example that you really use for each, and you will not forget it.

## Questions from the viva

- “Is the monitor part of the CPU?” The box under the table is not the CPU either. The CPU is a chip as large as a biscuit inside it.
- “Why does a PC need ROM if it has an SSD?” Because something has to tell it, when it is switched on, how to read the SSD.
- “Does more RAM make a program correct?” No, only quicker, and only if there was too little.

## Open an old one

Ask a repair shop for a dead PC and a screwdriver. Pull no plug out; the machine is not connected to the mains, and it stays that way. Leave the metal box of the power supply closed, for it can hold a charge. Find the CPU under its fan, the RAM strips, the disk, the round battery that keeps the clock going. Take a photograph and write the names on it, with one sentence for each part: *What would happen if I took this away?* Hang it up beside your desk until the examination.
