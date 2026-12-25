## What happens in a billionth of a second

A processor at 3 GHz takes 3 billion tiny steps a second. One step is so short that light gets only about 10 cm far. What the CPU does in these steps is surprisingly dull: it fetches one instruction, works out what it means, and does it. Then again. Everything on your screen is built from that.

## The five registers, sorted by one question

Ask of each register: does it hold an **address** (where?) or a **value** (what?)?

| Register | Address or value | Its job |
| PC, program counter | address | where the **next** instruction is |
| MAR, memory address register | address | where the CPU is looking **right now** |
| MDR, memory data register | value | what has just come from memory or is going there |
| CIR, current instruction register | value | the instruction being decoded |
| ACC, accumulator | value | the result of the last calculation |

Most mix-ups disappear with that. MAR has an A for *address*. MDR has a D for *data*.

## Follow one instruction

Memory place 20 holds the instruction “add the number in place 31”. Place 31 holds the number 6. The ACC holds 10.

| Step | PC | MAR | MDR | ACC |
| start | 20 | | | 10 |
| copy the address | 20 | 20 | | 10 |
| count on by one | 21 | 20 | | 10 |
| fetch | 21 | 20 | add 31 | 10 |
| decode, look up place 31 | 21 | 31 | 6 | 10 |
| execute | 21 | 31 | 6 | 16 |

Notice that the PC has moved on **before** the instruction is finished. And the MAR and MDR are used twice: once for the instruction and once for the number it needs.

!cycle Fetch ; Decode ; Execute

## Clock, cores, cache: a school kitchen

| Part | In the kitchen | It helps when | It doesn’t help when |
| clock speed | how fast the cook works | always, a little | the cook waits for ingredients |
| cores | the number of cooks | there are separate dishes | one egg has to boil |
| cache | the counter next to the stove | the same things are used often | each item is used only once |

So a computer with 8 cores isn’t twice as fast as one with 4. Two cooks don’t boil an egg in half the time.

::: Which one would you buy?
? You edit long videos. A: 4 cores, 4 GHz. B: 8 cores, 3.5 GHz.
Video can be cut into pieces, and every core takes one
4 × 4 = 16 and 8 × 3.5 = 28 billion cycles a second, at most
= B, for this job
:::

For an older game that uses only one core, A would be the better choice. There is no “best” CPU without a task.

## Computers that don’t look like computers

ICD2O looks at hardware you meet in daily life and at work. An **embedded system** is a computer inside something else, built for one job.

- the card reader on a city bus
- a greenhouse in Leamington that opens its roof vents when it gets too warm
- a block heater timer
- the anti-lock brakes that pulse on an icy road

Such a chip can be small and slow. It needs little power, it starts at once and it doesn’t have to run a browser. A general-purpose computer is the opposite: it can do any job, and it pays for that with cost and energy.

## Look inside your own device

On a Chromebook or a laptop, open the settings and look for “About” or “System”. Write down the processor, the number of cores and the RAM. Then answer in one sentence each:

1. Which of the three do you notice most when 20 tabs are open?
2. Which part could be replaced, and which is soldered in?
3. What would *you* need more of, and for which task?

That third answer is the one that sales people never ask you for.
