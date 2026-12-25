## A kitchen with one very fast cook

The cook can only do small things: fetch an egg, crack it, stir once. But she does each of them in less than a billionth of a second, and she never gets bored. That is the **processor** (CPU). Around her there are places to put things, and the nearer they are, the less fits in.

| In the kitchen | In the computer | How quick? | After a power cut |
| her two hands | registers | at once | empty |
| the worktop | cache | very quick | empty |
| the kitchen table | RAM | quick | empty |
| the store room | SSD or hard disk | slow | still there |
| the card on the wall: “light the oven first” | ROM | read only | still there |

Everything you *use at the moment* has to lie on the table. What you *want to keep* belongs in the store room. When you save a document, it is carried from RAM to the SSD.

## Three steps, over and over

!cycle Fetch the next instruction from RAM ; Decode it: what is to be done? ; Execute it | This circle runs billions of times a second.

**Fetch** brings the instruction in. **Decode** finds out what it means. **Execute** does it: add two numbers, compare them, move one, or jump to another place in the program.

The number of turns is counted in **hertz**. A clock speed of 3 GHz means three billion ticks a second. While you read this line, that is several billion.

## So what makes a computer fast?

It depends on what is holding it up. Ask *where is the queue?*

::: Three complaints
? Which part would help?
“With twenty tabs open, everything crawls.” The table is full: more RAM.
“It needs two minutes to start and to open files.” The way to the store room is long: an SSD in place of a hard disk.
“My video takes hours to finish.” The cook has too much work: a quicker CPU or more cores.
= Buy the part that people are waiting for.
:::

**Two cores are two cooks.** They are twice as fast only if the work can be shared. Two cooks cannot boil one egg in half the time.

When the table is full, the computer puts some things on the floor of the store room for a while. This is called **virtual memory**. It keeps the program alive, but it is slow, and you notice it.

## The house has a manager

Someone has to decide who may use the table and when. That is the **operating system**: Windows, macOS, Linux, Android, iOS. It

- shares the memory among the programs,
- gives each program its turn on the CPU,
- keeps the files in their folders,
- speaks to the printer, screen and keyboard through drivers,
- checks who is logging in.

Programs that keep the computer healthy, such as backup or anti-malware software, are called **utilities**. Together with the operating system they are *system software*. What you actually want to do, writing, drawing, playing, is done with *application software*.

A quick test: would the program make sense if you never wanted to *produce or enjoy* anything? A virus scanner, yes. A drawing program, no.

## Hidden computers

Most processors are not in computers at all. There is one in the washing machine, several dozen in a car, one in the bank card in your pocket. These are **embedded systems**, built for one single job.

## Mixed up again and again

- **RAM and storage.** “My phone has 128 GB of memory” usually means storage.
- **ROM and RAM.** ROM keeps the first instructions for switching on. You do not save your photos there.
- **SSD and HDD.** Only the hard disk has parts that turn. That is why an SSD survives a fall more easily.
- **Motherboard and CPU.** The motherboard connects. The CPU works.

## Look inside

On your own computer open the task manager (Windows) or the activity monitor (Mac). Find the line for memory. Then open ten tabs with videos and watch it climb. Close them again. You have just seen the table fill up and being cleared.

## Check yourself

1. Which of these are empty after a power cut: SSD, RAM, cache, ROM?
2. A CPU has 3.5 GHz. How many ticks are there in two seconds?
3. A laptop with a fast CPU is slow whenever many programs are open. What do you suggest?

*Answers: 1. RAM and cache. 2. Seven billion. 3. More RAM.*
