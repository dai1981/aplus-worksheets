## A cook who only reads one line at a time

Imagine a cook with a very bad memory. He goes to the book, reads *one* line, understands it, does it, goes back, reads the next. Boring? But he does it a thousand million times a second. That is the **CPU**.

!cycle fetch ; decode ; execute | Fetch, understand, do, and again from the beginning

- **Fetch**: get the next instruction out of RAM
- **Decode**: what does it mean?
- **Execute**: do it: add, compare, jump

::: Which phase?
? The control unit finds out that the bit pattern means “add”.
= decode
:::

## Who works in the kitchen

| Part | Task |
| control unit | gives the orders |
| ALU | calculates and compares |
| registers | hold the one number that is needed this very moment |
| cache | small shelf right beside the stove |
| RAM | the kitchen table |
| drive | the pantry |

The further down, the more room and the longer the walk. This is why the CPU keeps in the **cache** whatever it has just used: probably it will need it again.

::: Sort from fast to slow
? SSD, cache, RAM, registers
= registers, cache, RAM, SSD
:::

## Volatile and not

**RAM** forgets everything when the power goes. **ROM** and the drive do not. ROM holds what is needed right at the beginning. In robots the programs lie in **flash memory**: off at night, on in the morning, and it still knows how to drive.

::: Explain it
? Your robot forgets after each start how often it has turned, but not how to drive. Why?
= The counter is in RAM, the program in flash memory.
:::

## What makes it fast

1. **Clock speed**: how many beats per second. 16 MHz means 16 million.
2. **Cores**: how many cooks.
3. **Cache**: how large the shelf by the stove is.

Eight cooks do not make a soup eight times as fast if it simply has to boil for an hour. More cores only help if the work can be *divided*.

::: Do more cores help?
? (a) making 1 000 photos smaller (b) one long calculation in which each step needs the one before
= (a) yes, share them out (b) hardly
:::

## Microcontroller: a whole kitchen on one chip

In a robot kit there is usually no large processor but a **microcontroller**: CPU, RAM, flash and the pins for the sensors, all in one piece, for less than the price of a school shirt. Compared:

| | Laptop | Microcontroller |
| Clock | about 3 000 MHz | 16 to 240 MHz |
| RAM | 8 000 000 KB | 2 to 500 KB |
| Runs | many programs | **one** |
| Power | needs a charger | lives on small batteries |

A tiny memory teaches good manners: do not store a thousand readings if only the average is needed.

::: Does it fit?
? A controller has 2 000 bytes of RAM. You want to store 600 readings of 4 bytes each.
600 × 4 = 2 400
= No. Store fewer, or add them up as you go.
:::

**Embedded systems** are such computers inside other things: washing machine, taxi meter, traffic light, pacemaker. There are far more of them than laptops.

## The operating system

On a laptop somebody has to share out the kitchen among many cooks: who gets RAM, who the CPU, who may print. That is the **operating system**. In truth the CPU jumps to and fro so quickly between the programs that you think they are running at the same time.

::: System or application?
? (a) Windows (b) a drawing program (c) the anti-malware scanner
= (a) system (b) application (c) system: a utility
:::

## A computer made of people

Six people, no electronics. **RAM**: someone with numbered cards on which instructions and numbers stand. **Control unit**: reads and gives orders. **ALU**: calculates. **Register**: holds up *one* number on a slate. **Clock**: claps. **Output**: calls out. Write a program of six cards, such as *load box 7 – add box 8 – store in box 9 – show box 9*. The clock begins slowly. How fast can you become before somebody drops a card? Now you know why computers get *hot*. In the end: which person had the least to do? How could one make better use of them?
