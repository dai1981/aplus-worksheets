## Behind the scenes at the Opera House

During a performance nobody in the audience thinks about the stage manager. She says who goes on when, which room's free, who gets which key, and when the light changes. If she does it well, you don't notice her at all. The **operating system** (OS) is the same: Windows, macOS, Linux, Android, iOS.

| Job of the OS | On the stage |
| **user interface** | signs, doors, the desk in the foyer |
| **memory management** | who gets which dressing room |
| **multitasking** | who's on stage for how many minutes |
| **peripherals and drivers** | talks to light, sound, curtain |
| **user management** | keys and passes |
| **file management** | the props store with labels |

::: Which job is it?
? a) Your sister can't open your folder. b) A new printer's plugged in and works. c) Music's playing while you write. d) You move *essay.docx* into *English*. e) A closed app gives its RAM back.
= a) user b) peripherals: a driver c) multitasking d) files e) memory
:::

## Many at once? Nearly.

A core can only do one thing. The OS gives each program a tiny slice of time, some thousandths of a second, and then it's the next one's turn. So fast that it looks like "at the same time".

::: 5 programs, each gets 10 ms in turn. How often's yours on in one second?
one round 50 ms, 1000 ÷ 50
= 20 times. Far more often than you'd notice
:::

## Drivers: interpreters for devices

The OS says *print page*. Each printer wants it differently. The **driver** knows both languages.

::: After an update the webcam's black, although it's plugged in. What do you check?
= the driver: update it or go back to the old one. And whether the app has permission
:::

## Two faces

**GUI:** windows and icons, easy to learn. **Command line:** typing.

::: Rename 800 photos from *IMG_...* to *Uluru_...*
= By clicking: an hour. On the command line: one line. That's why professionals like it
:::

## The cleaning and repair crew: utilities

| Utility | What it does |
| **encryption** | the disk's no use to a thief |
| **compression** | makes files smaller |
| **anti-malware** | looks for harmful programs |
| **backup** | makes copies |
| **defragmentation** | puts pieces of files next to each other again |

!cells A* A* B! C~ A* C~ B! A* noidx | File A lies in three separate places.

::: Hard disk or SSD: who needs to be defragmented?
= A **hard disk**: the head has to jump. An SSD reaches every place equally fast, and unnecessary writing only wears it out
:::

## Full or incremental

**Full:** everything, each time. **Incremental:** only what's changed since the last backup.

::: 200 GB, 5 GB change each day. Full on Sunday, then six times incremental
200 + 6 × 5
= 230 GB instead of 1,400
:::

::: On Saturday morning the disk dies. What do you need?
= The full one from Sunday **and** all the incremental ones since then, in order. If Wednesday's is missing, it's incomplete. So: quick to make, slow to restore
:::

## OS, utility or application?

::: Sort
? a) spreadsheet b) disk clean-up c) Android d) game e) virus scanner f) file manager
= application: a, d. Utility: b, e. OS: c. f belongs to the OS
:::

## Be the stage manager

Open the task manager (Windows) or Activity Monitor (Mac). Which program needs the most RAM, which one the most CPU? How many processes are running that you've never started? Look up three of them. Then make a maintenance plan for your family's computers: updates, backup, clean-up, who may do what. One page, that somebody who doesn't know anything about it can follow.
