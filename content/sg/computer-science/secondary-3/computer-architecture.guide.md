## A hawker stall with a very fast cook

Picture a stall at Maxwell. The **cook** can do only small steps, but he is incredibly quick. Beside him is a **counter** with the ingredients for the orders he is working on. At the back is a **storeroom** that holds far more, but walking there takes time. When the stall closes, the counter is wiped clean. The storeroom keeps everything.

| At the stall | In the computer |
| cook | processor |
| counter | main memory (RAM) |
| storeroom | secondary storage |

Most questions of this unit can be answered from this picture. *Why does the computer copy a program into main memory first?* Because the cook does not run to the storeroom for every onion.

!flow Storage ; Main memory ; Processor ; Screen

## What each part does

- **Processor**: carries out instructions and works with data.
- **Main memory**: holds the programs and data in use now. RAM loses them without power. A small part, ROM, keeps the start-up instructions.
- **Secondary storage**: keeps programs and files for later, with or without power.
- **Input and output devices**: bring data in (keyboard, microphone, camera) and show results (screen, loudspeaker, printer). A touch screen does both.

::: Which is it?
? You type an essay, a lorry cuts a cable and the power fails. You had not saved.
the text was in main memory
RAM needs power to hold its data
nothing had been written to secondary storage
= The new text is lost. Saving means copying from main memory to secondary storage.
:::

## Two buses, two jobs

A bus is a bundle of tiny lines that carry bits side by side.

- The **address bus** says *where*. It runs one way, from the processor to memory.
- The **data bus** carries *what*. It runs both ways, because the processor reads and writes.

Think of a letter box in an HDB block. The unit number is the address and the letter is the data. A longer unit number would allow more boxes. A wider slot would let more paper in at once.

::: How many places can be named?
? The address bus has 5 lines.
each line is 0 or 1
2 × 2 × 2 × 2 × 2 = 32
= 32 locations, numbered 0 to 31
:::

Each extra line **doubles** the number of locations: 6 lines give 64, 10 lines give 1024, 16 lines give 65 536.

```py
for lines in (5, 6, 10, 16):
  print(lines, "lines:", 2 ** lines, "locations")
---
5 lines: 32 locations
6 lines: 64 locations
10 lines: 1024 locations
16 lines: 65536 locations
```

The data bus asks for another sum. If it is 32 bits wide, it moves 32 ÷ 8 = 4 bytes in one transfer. Five transfers move 20 bytes.

Some questions join the two. A memory has 10 address lines and each location holds 2 bytes: 1024 × 2 = 2048 bytes.

## Ports: how things are plugged in

The syllabus names three interfaces. Learn one good use for each.

| Interface | Joins |
| USB | keyboard, mouse, thumb drive, printer; also gives power |
| HDMI | a screen or projector; picture and sound in one cable |
| PCI Express | cards inside the computer, such as a graphics card or a fast SSD |

## Say it in exam words

A question with 2 marks wants two points. Compare these answers to *"State the purpose of main memory."*

- "It stores things." Too vague: storage does that too.
- "It holds the programs and data that the processor is using at the moment." One clear point. Add "and loses them when the power is switched off" for the second.

## Look around you

1. Find the specification of a laptop in a shop at Funan or online. Which number is the main memory and which is the storage? (The storage is much bigger.)
2. Count the USB and HDMI ports on a device at home.
3. Open twenty browser tabs. Which part gets full first, and what do you notice?
