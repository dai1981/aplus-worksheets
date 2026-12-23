## Between you and the metal

!flow You ; App: "Save!" ; Operating system ; SSD | No app is allowed to grab the hardware by itself.

If each program had to know how your SSD, your printer, and your screen work, every game would need a thousand versions. The **operating system** (OS) solves that: apps ask it, and it knows the hardware. Windows, macOS, Linux, Android, iOS.

::: System or application?
? Browser, antivirus, Android, spreadsheet, driver, game
Does it help the *computer*, or does it do *your* task?
= system: antivirus (a utility), Android, driver. Application: browser, spreadsheet, game.
:::

## Job 1: one processor, forty programs

Music is playing, a file is loading, and you are typing. With one core! How? The OS lets each program run for some milliseconds, stops it, and takes the next. It goes so fast that everything *seems* to happen at the same time.

!cells Core: Music* Mail! Text Music* Mail! Text noidx | Time slices. This is called multitasking, and the part that decides is the scheduler.

::: How often is it my turn?
? 20 programs share one core, each gets 5 ms. How long must one of them wait?
19 others × 5 ms = 95 ms
= About a tenth of a second. You hardly notice. With 200 programs it would be a whole second.
:::

## Job 2: who gets which memory?

Each program receives its own piece of RAM. If it reaches into the piece of another one, the OS stops it. That is a good thing: otherwise a badly written game could read your passwords from the browser. And if the RAM gets too full, the OS moves something to the SSD (virtual memory).

## Job 3: devices and drivers

A **driver** is an interpreter for one device. The OS says "print," and the driver turns it into the commands of just *this* printer.

::: The new printer prints only strange signs
? The cable is fine. What do you check?
The computer is speaking the wrong "dialect."
= The driver: install the right or a newer one.
:::

## Job 4: users and rights

Each user has an account with settings, files, and **rights**. A guest may not install programs. Why not simply make everybody an administrator? Because a virus always has the same rights as the person who started it!

## Job 5: files

On the disk there are only numbered blocks. The OS makes folders and names out of them and remembers which blocks belong to which file. When you *delete* a file, mostly only the **entry** is removed. The contents remain until something else is written over them. That is how a rescue program can bring back deleted photos – and strangers can do it with a computer you have sold.

## Job 6: the user interface

| | How? | Good for |
| **GUI** | windows, icons, mouse, finger | everybody; you see what is possible |
| **CLI** | typed commands | professionals, servers; can be automated |
| **voice** | speaking | hands full, or blind |

::: A thousand photos
? You want to rename 1,000 photos from IMG_0001 to Rome_0001. GUI or CLI?
= In the GUI you would click for hours. In the CLI it is one line. That is why professionals love it.
:::

## Utilities: the janitors

| Tool | What it does | Careful! |
| **defragmentation** | puts scattered pieces of files next to each other | only for hard disks |
| **compression** | makes files smaller | |
| **encryption** | makes a stolen laptop worthless to the thief | if you lose the key, it is all gone |
| **backup** | makes copies | test the way back, too! |
| **anti-malware** | finds malicious programs | needs updates |

### Defragmentation, seen from above

!cells before: A* B! A* C B! A* _ C / after: A* A* A* B! B! C C _ noidx | The same files. Afterward the head no longer has to jump.

A hard disk has a moving arm. Each jump costs about 10 ms. An **SSD** has no arm: all places are equally close. There defragmenting brings nothing and only wears out the cells.

### Full or incremental backup?

- **Full:** copies everything. Slow and large, but quick to restore.
- **Incremental:** only what has *changed since the last backup*. Quick and small, but for restoring you need the full one *and all* the small ones.

::: How much space?
? 200 GB of data, 2 GB change per day. Compare one week: (a) a full backup each day (b) full on Sunday, then six times incremental.
(a) 7 × 200 = 1,400 GB
(b) 200 + 6 × 2 = 212 GB
= (b) saves nearly 1,200 GB. But if Tuesday's piece is damaged, everything after it cannot be restored correctly.
:::

## What happens when you press the button?

1. The CPU starts at a fixed address in **ROM**.
2. The program there tests: is there RAM? a keyboard? a disk?
3. It looks for the operating system on the SSD and loads it into RAM.
4. The OS loads the drivers and shows the login.

The word *booting* comes from "to pull oneself up by one's bootstraps": the computer has to load a program although it has no program loaded yet.

**Look around:** open the Task Manager (Windows) or the Activity Monitor (Mac). How many processes are running now? Which one needs the most RAM? How many of them did *you* start?
