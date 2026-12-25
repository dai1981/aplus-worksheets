## Monday morning in the computer room

Thirty people log in at ten past nine. They print, they open a browser, they save. Nobody thinks about it, and that is the best compliment for an **operating system**. You notice it only when it is missing. Let us go through that lesson and see who was working in the background.

| What happens in the room | Who looked after it |
| Aoife types her password and finds *her* files | user management |
| she double-clicks a folder | user interface |
| the browser, the music and the editor run side by side | memory management and multitasking |
| the printer takes 30 jobs without mixing them up | peripheral management, with a driver and a queue |
| she renames a file and moves it | file management |

These five are the usual list. If you can tell the story, you do not have to learn it.

## How can it do ten things at once?

Mostly it does not. The operating system gives each program a tiny slice of time, a few thousandths of a second, then it is the turn of the next. It goes round so quickly that you take it for *at the same time*. This is **multitasking**. With several cores there is some that is genuinely parallel as well.

Each program also gets its own piece of RAM, and it may not look into its neighbour’s. If one crashes, the others go on.

## A driver is an interpreter

There are thousands of printers, and each has its own commands. The word processor cannot know them all. So it says only “print this page”. The **driver**, written by the maker of the printer, translates. The wrong driver gives you pages full of odd signs. The first cure for a strange device is nearly always a new driver.

## Windows or a command line?

A **graphical interface** can be used without learning. A **command line** has to be learnt, but then one line does what would take four hundred clicks:

```text
ren *.jpeg *.jpg
```

It renames every picture in the folder. Servers often have no graphical interface at all. It would cost memory and nobody is sitting in front of them.

## The caretakers: utility software

- **Encryption** makes a lost laptop worthless to the finder.
- **Compression** makes files smaller.
- **Backup** keeps copies for the bad day.
- **Anti-malware** looks for known and for suspicious programs.
- **Defragmentation** tidies a hard disk.

The last one needs a picture. On a hard disk a file may lie in pieces, wherever there was room.

!cells noidx before: A* B~ A* _ B~ A* _ B~ / after: A* A* A* B~ B~ B~ _ _ | Before: the reading head has to jump. After: each file lies in one piece and the free space is together.

An **SSD** has no head that has to travel. Every place is equally quick to reach. Tidying gives you nothing there and uses up the cells. So: hard disk yes, SSD no.

## Which backup?

::: A school with 200 GB of files, about 4 GB of them changed each day
? How much is copied in five days?
Full every day: 5 × 200 = 1,000 GB
Full on Monday, then only the changes: 200 + 4 × 4 = 216 GB
= Full: 1,000 GB, incremental: 216 GB
:::

An **incremental** backup is quick and small. But to get everything back on Friday you need Monday’s copy *and all four* of the others. If Wednesday’s is damaged, you are stuck. The full backup is slow to make and easy to bring back.

A rule that many people use is 3-2-1: three copies, on two kinds of storage, one of them in another building.

And try it out. A backup that nobody has ever restored is only a hope.

## System or application?

Ask: *Did I buy the computer in order to do this?* You bought it to write, to draw, to play. That is **application** software. Everything that only helps the computer to run is **system** software.

The hard cases: a photo editor is an application. A program that makes photo files smaller is a utility. A browser is an application, even though it came with the system. Being there from the beginning does not decide it.

## Check yourself

1. Which task of the operating system stops two programs from writing into the same piece of RAM?
2. A new scanner is not recognised. What is probably missing?
3. Somebody defragments an SSD every week. What do you tell them?

*Answers: 1. Memory management. 2. The driver. 3. It brings no speed and wears the drive out.*
