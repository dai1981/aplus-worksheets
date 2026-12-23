## Layers, like a cake

When you tap "Print," the app does not know how your printer works. It asks someone who does.

!flow App:_"Print_this" ; Operating_system ; Driver ; Printer | Each one talks only to its neighbor.

- The **app** knows what *you* want.
- The **operating system (OS)** knows everything that is going on in the computer.
- The **driver** speaks the language of exactly this printer.
- The **hardware** does the work.

Because of these layers the same app runs on a thousand different laptops. The programmer does not need to know your printer.

## What the operating system does all day

| Job | In everyday words |
| **processor management** | Whose turn is it? Each program gets the CPU for a few thousandths of a second. It looks as if all ran at once. |
| **memory management** | Who gets which part of the RAM? No program may look into the part of another. |
| **file management** | folders, names, where each file lies |
| **device management** | keyboard, screen, printer, through the drivers |
| **security** | users, passwords, who may open what |
| **user interface** | windows, icons, touch |

::: Which job?
? (a) You drag a photo into another folder. (b) Music goes on while you type. (c) Your brother cannot open your files. (d) You plug in a new mouse, and it works.
= (a) file management; (b) processor management; (c) security; (d) device management with a driver
:::

## System software or application?

Ask: *Does it help the computer, or does it help me with my work?*

- **Applications:** word processor, browser, game, photo editor, calculator
- **System software:** the OS and small helpers called **utilities**

| Utility | What it does |
| antivirus | looks for harmful programs |
| backup | makes copies of your files |
| compression | makes files smaller |
| defragmenter | puts the pieces of files on a hard disk back together |
| disk cleanup | throws away what is no longer needed |

A browser comes with the computer, but that does not make it system software. The computer would run without it. *You* could not look at web pages.

::: Defragment an SSD?
? A hard disk has an arm that must move to each piece of a file. An SSD has no arm. Does a defragmenter help an SSD?
= No. An SSD reaches each place equally fast, and the extra writing only wears it out.
:::

## The four parts that you must be able to explain

- **CPU:** *fetches* an instruction, *decodes* it (what does it want?), *executes* it. Then the next one, billions of times per second.
- **RAM:** fast and forgetful. It holds what is open now.
- **Storage:** slow (next to RAM) and faithful. It keeps files without power.
- **Input and output devices:** the doors to the world.

::: RAM or storage?
? "I closed the lid, and the battery died. My essay is gone, but the version from yesterday is still there." Explain it.
The essay of today was only in RAM. The version of yesterday had been saved to storage.
= RAM is **volatile**: without power it is empty. Storage is not.
:::

## Switch on: who is first?

1. A tiny program in a chip that never forgets (the firmware) wakes up and checks the parts.
2. It finds the operating system in storage and copies it into RAM.
3. The OS starts its helpers and shows you the login screen.

This is called **booting**. A restart helps so often because the RAM is emptied, and everything starts fresh.

## What makes a computer fast?

- **Clock speed** (GHz): steps per second.
- **Cores:** how many workers? Eight cores are not simply eight times as fast. Some work cannot be shared: nine cooks cannot boil an egg in one-ninth of the time.
- **RAM:** too little, and the OS must keep moving things to the slow storage.
- **SSD** instead of a hard disk: the programs start much faster.

::: Advice for a friend
? Her old laptop takes three minutes to start, but then it is quick enough. What would help most?
Starting means reading from storage.
= An SSD. A faster CPU would do little.
:::

## Hardware and software meet

A fitness band: sensor → analog signal → chip → software counts the peaks → screen. For a *project* always ask both questions: Which **device** collects the data? Which **program** makes sense of it?

**Plan one:** a flowerpot that tells you when it is thirsty. Which sensor (input), which rule (software), which signal (output)? What must be stored if you want to see a chart of the last month?
