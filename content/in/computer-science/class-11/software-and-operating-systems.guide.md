## Who runs the hotel?

A guest sees the reception, the menu and the bed. He does not see the electrician, the laundry or the man who hands out the keys at five in the morning. A computer is such a hotel. The guests are the **application programs**. The staff behind the scenes are the **system software**, and the manager is the **operating system**.

!flow User ; Application software ; Operating system and drivers ; Hardware | Each layer speaks only with its neighbour

| Kind | Whom does it serve? | Examples |
| operating system | the machine and every program | Windows, Linux, macOS, Android |
| device driver | one particular device | the driver of a scanner |
| utility | the health of the system | antivirus, backup, file compression |
| language translator | the programmer | compiler, interpreter, assembler |
| application | the user’s own work | Tally, a browser, a photo editor |

::: The question that decides
? A program defragments the disk. System or application software?
Does it do a job for your letter, your accounts, your picture? No.
It looks after the machine.
= system software, more exactly a utility
:::

**Generic** application software suits many people (word processor). **Specific** or customised software is made for one task (the booking system of a hospital).

## The manager’s five desks

1. **Process management.** Twenty programs want one processor. The OS gives each a slice of a few milliseconds and changes over so quickly that they seem to run together.
2. **Memory management.** It assigns rooms in the RAM and takes care that no program enters the room of another. If all rooms are taken, it moves something to the disk for a while; this is slow, and you hear the machine groaning.
3. **File management.** Names, folders, permissions: who may read, who may write?
4. **Device management.** Two people print at the same time, and yet the pages do not get mixed. The jobs queue up.
5. **User interface.** With windows and icons it is a **GUI**; with typed commands a **CLI**. Your phone adds touch and voice.

Protection by login and rights is often counted as a sixth.

::: Which desk is responsible?
? (a) A song goes on while you type. (b) “Access denied.” (c) A third app opens and the first one starts again from the beginning when you return.
(a) is a matter of dividing time. (b) concerns rights to a file.
(c) The first one had been thrown out of the RAM.
= (a) process, (b) file, (c) memory management
:::

## Three translators

The processor understands machine language only, zeros and ones. Three interpreters stand between it and us.

| | Works on | Manner |
| Assembler | assembly language, such as `ADD R1, R2` | nearly one line for one instruction |
| Compiler | a high-level language, such as C++ | the whole program at once, before running |
| Interpreter | a high-level language, such as Python | line by line, while running |

Think of a book from Malayalam. The compiler translates the entire book and gives you the finished copy. After that you read quickly and no longer need the translator. The interpreter sits beside you and translates aloud, sentence by sentence, each time anew.

What follows from that:

- After **compiling**, all syntax errors are reported together, and the finished program runs fast, without the compiler.
- With an **interpreter** you see the result at once, and the search for errors is easier, but it has to be present each time and is slower.

::: Prove that Python goes line by line
? A program has `print("Hello")` in line 1 and `print(10 / 0)` in line 2. What does the user see?
Line 1 is executed before line 2 is reached.
Then the run-time error comes.
= Hello, and after that a ZeroDivisionError
:::

(Strictly speaking, Python first translates the file into an intermediate code, and so a *syntax* error in line 50 stops everything before line 1 appears. For the examination: Python is an interpreted language.)

## From the button to the picture

What happens when you switch on? The firmware in the ROM (BIOS or UEFI) tests the hardware: this is called POST. It finds the disk, loads the first part of the operating system into the RAM, and hands over. This process is **booting**. A restart is a warm boot, switching on is a cold boot.

## Open source at home

Linux is free to run, study and change. Android is built upon its core. **BOSS** (Bharat Operating System Solutions), made by C-DAC, is a Linux with Indian languages. Kerala’s schools have been working with free software for many years. If you have an old PC that groans under Windows, a light Linux can give it a second life.

## Sentences to be repaired

- “MS Office is an operating system.” → application software
- “The compiler runs line by line.” → That is the interpreter.
- “A driver is somebody who uses the computer.” → a program that explains a device to the OS
- “Antivirus is application software.” → usually counted as a utility, and so as system software

## Watch the manager at work

Open the Task Manager (Windows: Ctrl+Shift+Esc) or, in Linux, type `top`. Sort by memory. Start a video, then a second one, and look at how the figures move. Note the five most hungry programs and find out for each: application, utility or part of the system? Take a screenshot for the report file, and write one sentence below it: *Why does the machine show more than a hundred processes although I have opened only two programs?*
