## CSIRAC hums in Melbourne

In 1949 one of the first computers in the world was running in Sydney: **CSIRAC**. It weighed several tonnes, had around 2,000 valves and could do about 1,000 instructions a second. It could even play music, probably as the first computer anywhere. Today it stands in Melbourne, and it's the only one from the first generation that's still complete. The amazing thing: it worked by the same plan as your phone.

## The plan: everything in one memory

**Von Neumann architecture:** instructions **and** data are in the same memory, both as numbers. That's why you can load a new program without rewiring the machine.

!draw 520 190 ; r 10 20 210 150 #f3f8f5+#0b7a43 8 ; t 115 42 "CPU" 15 #0b7a43 ; r 25 55 85 32 #fff+#888 5 ; t 67 76 "PC" 13 #222 ; r 120 55 85 32 #fff+#888 5 ; t 162 76 "MAR" 13 #222 ; r 25 95 85 32 #fff+#888 5 ; t 67 116 "ACC" 13 #222 ; r 120 95 85 32 #fff+#888 5 ; t 162 116 "MDR" 13 #222 ; t 115 153 "control unit + ALU" 12 #555 ; r 340 20 170 150 #fff8ec+#c98a1b 8 ; t 425 42 "memory" 15 #a86c0b ; t 425 72 "12: LOAD 30" 13 #222 ; t 425 94 "13: ADD 31" 13 #222 ; t 425 116 "30: 7" 13 #222 ; t 425 138 "31: 5" 13 #222 ; > 224,71 336,71 #0b7a43 "address" 3 ; > 336,111 224,111 #c98a1b "contents" 3 | Programs and data live next door to each other.

| Register | Holds |
| **PC** program counter | where the **next** instruction is |
| **MAR** memory address register | the address that's needed **now** |
| **MDR** memory data register | what came from there |
| **ACC** accumulator | the result up to now |

A help: M**A**R – **a**ddress. M**D**R – **d**ata.

## Two rounds in slow motion

::: The PC says 12
1. MAR gets 12, PC goes to 13.
2. MDR gets *LOAD 30*.
3. The control unit understands: get what's in 30.
4. MAR gets 30, MDR gets 7, ACC gets 7.
= After the first round: PC 13, ACC 7
:::

::: And the second one?
MAR 13, PC 14, MDR *ADD 31*. Then MAR 31, MDR 5, ALU: 7 and 5
= PC 14, ACC 12
:::

::: What would happen if the PC weren't increased?
= The same instruction for ever
:::

## Faster, but how?

| | CSIRAC | a phone today |
| instructions a second | 1,000 | several thousand million |
| memory | about 2 kB | several GB |
| power needed | as much as some houses | about a light bulb |

Three screws: **clock speed** (more beats), **cores** (more at once), **cache** (less waiting).

::: Which screw helps?
? a) A game with only one thread jerks. b) Video editing: each picture by itself. c) The program uses the same table over and over again.
= a) clock speed; more cores hardly help b) cores c) cache
:::

::: Why not simply 50 GHz?
= Heat. That's why makers have been adding cores instead for about 20 years
:::

## Small ones everywhere

An **embedded system** has one single job and is hidden in something else: washing machine, traffic light, pacemaker, the ear tag of a cow, the drip irrigation in a vineyard. It's cheap, saves power, often runs for years without a break. In exchange it can do nothing else.

::: Embedded or not?
? a) laptop b) smoke alarm c) petrol pump d) phone
= b and c. The phone can load any program
:::

## Play CSIRAC

Chalk eight boxes in the schoolyard: four with instructions, four with numbers. One's the PC (she moves from box to box), one the MAR, one the MDR (he runs and fetches), one the ALU. Let your program work out 3 × 4 with LOAD, ADD and STORE. Count the steps and stop the time. How many instructions a second do you manage? And how long would you need for what a phone does in one second?
