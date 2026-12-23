## The caretaker

At a school you see teachers and pupils. You notice the caretaker only when he isn’t there: doors locked, heating cold, bins full. The **operating system** is just the same. It is not what you *want* to do with a computer, but without it nothing works.

::: System or application?
? a) word processor b) Windows c) anti-malware d) browser e) printer driver f) backup program
= application: a, d. system: b, c, e, f. Of these c and f are *utilities*
:::

## Five jobs, as seen on an ordinary morning

> You switch on. A picture with your name comes up (**user management**). You type a password, your desktop appears with a click (**user interface**). You open the browser and music at the same time (**memory management and multitasking**). You plug in a stick, and it appears by itself (**peripheral management**). You make a folder "French" and drag a file into it (**file management**).

::: Which job?
? a) Your sister can’t open your files. b) Two programs don’t write over each other in RAM. c) A new mouse needs software. d) `essay.docx` is renamed.
= a) user management b) memory management c) peripherals: a *driver* d) file management
:::

## Multitasking: a juggler’s trick

One core can do only *one* thing at a time. So why does the music play while you type?

!pixel 1100110011001100 0011001100110011 | Two programs take turns, hundreds of times a second. Top: music. Bottom: typing.

The operating system gives each program a tiny slice of time. For us it looks like "at the same time".

::: What is a driver?
= A piece of software that translates between the operating system and *one particular* device. The OS says "print page 1", the driver knows how precisely this printer wants to be told
:::

## Interfaces

| | For whom? | Good | Less good |
| GUI (windows, icons) | nearly everyone | nothing to learn by heart | needs memory |
| command line | experts, servers | quick, can be automated | you have to know the commands |
| voice, touch | on the move; people who can’t use a mouse | natural | misunderstandings, noise |

::: One line in place of 500 clicks
? `mv *.jpg photos/`
= Moves *all* files ending in .jpg into the folder *photos*
:::

## Utilities: what, why, and when *not*

**Defragmentation.** Files on a hard disk are in pieces all over the place, because gaps are filled after deleting. The arm has to jump about.

!draw 440 116 ; r 20 14 40 34 L+K 0 ; r 60 14 40 34 Y+K 0 ; r 100 14 40 34 W+K 0 ; r 140 14 40 34 L+K 0 ; r 180 14 40 34 H+K 0 ; r 220 14 40 34 Y+K 0 ; r 260 14 40 34 L+K 0 ; r 300 14 40 34 W+K 0 ; r 340 14 40 34 H+K 0 ; r 380 14 40 34 L+K 0 ; r 20 68 40 34 L+K 0 ; r 60 68 40 34 L+K 0 ; r 100 68 40 34 L+K 0 ; r 140 68 40 34 L+K 0 ; r 180 68 40 34 Y+K 0 ; r 220 68 40 34 Y+K 0 ; r 260 68 40 34 H+K 0 ; r 300 68 40 34 H+K 0 ; r 340 68 40 34 W+K 0 ; r 380 68 40 34 W+K 0 | Top: before. Bottom: after. Each file (each shade) is in one piece, and the free space too.

::: Three marks
? *Explain how defragmentation improves performance.*
= It moves the parts of a file so that they lie next to one another (1). The read head has to move less (1), so files open faster (1). With an SSD it is no use: it has no head
:::

**Backup: full or incremental?**

| | Full | Incremental |
| what | everything, each time | only what is new since the last backup |
| time and room | much | little |
| restoring | quick: one copy | slow: the full one and then every one since |

::: Wednesday, the disk breaks
? Full backup on Sunday, incremental each evening. What do you need?
= Sunday’s, Monday’s and Tuesday’s, in that order
:::

**Encryption software**, **compression software**, **anti-malware** complete the set. For each one, learn *what it does* and *what for*.

::: What is wrong with this?
? *"Utility software makes the computer better."*
= "Better" says nothing. Say: *it carries out maintenance*, and give the example: "… for instance a backup program copies files, so that they can be restored"
:::
