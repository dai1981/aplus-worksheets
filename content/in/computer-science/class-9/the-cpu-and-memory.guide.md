## A sweet shop before Diwali

Come into the back room of a halwai. The master stands at the stove and does one step after another. Beside his hand lie the three spices he needs at this moment. On the table before him are the ingredients of today’s batch. In the store room behind the door there are sacks for the whole month. On the wall hangs a board that never changes: “Light the stove first.”

| In the shop | In the computer | Why it fits |
| the master | CPU | does the work, step by step |
| spices beside his hand | cache | tiny, reached at once |
| the table | RAM | today’s work; cleared in the evening |
| the store room | SSD or hard disk | large, slower, keeps everything |
| the board on the wall | ROM | start instructions; not changed |

If the table is too small, the master runs to the store room all the time. That is a computer with too little RAM: the CPU is quick, yet everything drags.

## Fetch, decode, execute

The CPU does not understand a program. It takes one tiny instruction, does it, and takes the next.

!cycle Fetch from RAM ; Decode: what is it? ; Execute it | The machine cycle. A 3 GHz processor has three billion clock ticks in a second.

Suppose the instruction says “add 5 to the number in register A”.

1. **Fetch**: the control unit gets the instruction from RAM.
2. **Decode**: it finds out that this is an addition and which numbers are needed.
3. **Execute**: the ALU adds, and the result goes to a register.

Inside the CPU three parts share the work. The **ALU** (arithmetic and logic unit) adds and compares. The **CU** (control unit) directs the traffic. The **registers** are a handful of places that hold the numbers being used at this very moment.

::: Who does it?
? A game must find out whether the score 480 is higher than the record 500. Which part of the CPU makes the comparison?
Comparing is a logic operation.
Logic and arithmetic belong together in one unit.
= the ALU
:::

## Volatile: a word worth a mark

**Volatile** memory forgets everything when the power goes. RAM and cache are volatile. ROM, SSD, hard disk and pen drive are non-volatile.

| Question | RAM | ROM |
| Can the user’s programs write to it? | yes | normally no |
| What happens without power? | everything is lost | everything stays |
| What lies in it? | open programs and files | the instructions for starting |
| Usual size today | several GB | a few MB |

Why not build a computer from non-volatile memory alone? Because it is slower. Why not from cache alone? Because it is costly. Every computer is a compromise between speed, size and price.

!steps SSD ; RAM ; Cache ; Registers | From large and slower to tiny and fastest

## A page that you type, seen from inside

You switch on. The instructions in **ROM** test the hardware and call the operating system from the SSD into **RAM**. You open the writing program; it is copied from the SSD into RAM too. You type; the letters live in RAM. You press Save; a copy goes to the **SSD**. The lights go out in the whole street. What was saved is there tomorrow. The last paragraph is not.

::: Where was the lost paragraph?
? Ritu wrote for an hour, saved after forty minutes, and then the power failed. What is still there and why?
What was saved lies on the SSD, which is non-volatile.
The last twenty minutes were only in RAM.
= the first forty minutes of work (many programs also save a copy by themselves; look for it)
:::

A laptop has a battery and would have gone on. A desktop needs a UPS for that.

## Sizes, from the smallest to the largest

A thousand photos of 3 MB need about 3 GB. A phone with 128 GB has room for them, but not for all in RAM. This is why the phone loads only what you look at.

A pair of questions that is mixed up again and again: “My phone has 128 GB memory” means storage. “It has 6 GB RAM” means working memory. A film that you download uses the first. Ten open apps use the second.

## Small computers that nobody calls so

A washing machine, a lift, the electricity meter, a digital thermometer: each has a small CPU with a program that never changes, built in to do a single job. This is an **embedded system**. It has no screen full of icons, often no hard disk, and it needs no operating system like yours.

## Sentences to repair

- “RAM stores my photos.” → The SSD stores them; RAM holds the one that you look at.
- “Cache is slower than RAM since it is smaller.” → It is smaller and faster.
- “The CPU stores the files.” → It processes; storage keeps.
- “More GHz always means a faster computer.” → Only if the other parts can keep up.

## Play the machine

This works with four people and a pack of slips. One is the RAM with ten numbered slips on the table: “take 7”, “add 5”, “double it”, “if more than 20, go to slip 9”, and so on. One is the control unit, who may fetch one slip at a time and read it aloud. One is the ALU with a calculator. One is the register and holds a single piece of paper with a single number. Go through the program, then faster. After three minutes everybody knows why a CPU is glad to have a cache.
