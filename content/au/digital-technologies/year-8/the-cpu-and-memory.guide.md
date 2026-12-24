## A ranger station with one ranger

There's one ranger. On the wall there's a long **list of jobs**. She goes there, **gets** the next one, **reads** what it means, **does** it, and goes to the list again. All day long. She isn't especially clever, but she's extremely fast: three thousand million jobs a second.

!cycle fetch ; decode ; execute ; go_to_next | The CPU never does anything else.

::: What's which?
? The job says: *Add 5 to the number in box 12.* a) She takes the slip from the wall. b) She sees: aha, adding. c) She does it.
= a) fetch b) decode c) execute
:::

## Who's in the station?

- **Control unit:** reads, and tells the others what to do.
- **ALU:** calculates and compares.
- **Registers:** the hands. Very few, but nothing's quicker.
- **Cache:** the pockets. What's needed often is kept there.

## Fast and small, slow and big

| Place | Size (about) | If one register step took 1 second ... |
| registers | a few hundred bytes | 1 second |
| cache | some MB | 4 to 40 seconds |
| RAM | 8 to 32 GB | some minutes |
| SSD | 256 GB to 2 TB | more than a day |
| internet, overseas | endless | years |

::: What does it tell you?
= Whoever has to fetch everything from the SSD is only waiting. That's why there's RAM, and that's why there's a cache in front of the RAM
:::

## RAM, ROM, storage

::: Which one is it?
? a) forgets everything when it's turned off b) contains what's needed to start up c) your photos are on it
= a) RAM (**volatile**) b) ROM c) secondary storage
:::

Why not just put everything into RAM? It's expensive, and it forgets.

## Three ways to be faster

1. **Clock speed:** she works faster. 3 GHz = 3,000,000,000 beats a second. But it makes her hot.
2. **More cores:** more rangers. 
3. **Bigger cache:** bigger pockets, fewer walks.

::: Does a quad-core do everything four times as fast?
? Think of: *One ranger needs 4 hours to walk along a creek. How long do four rangers need?*
= For the same creek, 4 hours. Four **different** creeks they can do at once. It only helps if the work can be divided
:::

::: The computer has 4 GB RAM and gets slow with ten programs open. A faster CPU?
= No. More RAM. Otherwise a faster ranger is just waiting faster
:::

## When there's no more room

If RAM is full, the system moves something to the SSD: **virtual memory**. It works, but see the table: from minutes to more than a day. You notice it by the jerking.

## Everything's binary

The jobs on the wall are numbers, too. *00101 01100* might mean: *add – box 12*. Program and data are in the **same** memory and look the same. Only the ranger knows whether she's reading a job or a number just now.

## Play CPU

Four people: control unit, ALU (with a calculator), RAM (cards with 16 boxes) and clock (claps). Write a program of at most 8 slips that multiplies 6 by 4, although your ALU can only **add**. How many claps does it take? What could you save with a "cache"?
