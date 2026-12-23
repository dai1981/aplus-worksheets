## A kitchen as a computer

| Kitchen | Computer | Job |
| the cook | **CPU** | does the work, step by step |
| the counter | **RAM** | what is needed right now |
| the shelf at her hand | **cache** | what is needed all the time |
| the pantry | **storage** (SSD, hard disk) | keeps everything, even at night |
| the sign "Turn on the stove first" | **ROM** | never changes, needed at the start |

Nobody cooks *in* the pantry. So the ingredients first have to come to the counter. When you open an app, it is copied from storage into RAM. That is why it takes a moment.

::: What happens to it?
? You type an essay. The power goes out. You had not saved.
It was only on the "counter": in RAM.
= Lost. RAM is **volatile**: without power it forgets everything. Saving means copying it to storage.
:::

## What the CPU does all day

Only three things, billions of times per second:

!cycle Fetch the next instruction ; Decode: what does it mean? ; Execute: do it | The fetch-decode-execute cycle

Let us look over its shoulder. In RAM there are both the program *and* the data:

!cells 0: LOAD_4 / 1: ADD_5 / 2: STORE_6 / 3: STOP / 4: 20* / 5: 7* / 6: _ noidx | The numbers on the left are addresses.

| Cycle | Fetch | Execute | Afterward |
| 1 | LOAD 4 | get the value from address 4 | in the CPU: 20 |
| 2 | ADD 5 | add the value from address 5 | in the CPU: 27 |
| 3 | STORE 6 | put it into address 6 | in RAM at 6: 27 |
| 4 | STOP | | finished |

Even *total = price + tax* turns into several such tiny steps.

::: Address or value?
? What does LOAD 4 bring: the number 4?
4 is the *place*, like a house number.
= No. It brings what lives at place 4: the number 20.
:::

### The parts of the CPU

- **Control unit:** the boss. It fetches and decodes and tells the others what to do.
- **ALU** (arithmetic logic unit): calculates and compares.
- **Registers:** a handful of tiny, extremely fast places for the value that is being worked on.

## What makes a computer fast?

- **Clock speed:** 3 GHz = 3 billion ticks per second.
- **Cores:** 4 cores = 4 cooks. But four cooks do not boil an egg faster. The work must be *divisible*.
- **Cache:** the more often used things lie close by, the less waiting.
- **Enough RAM:** if the counter is full, things must be carried back and forth to the pantry all the time.

::: What would help?
? (a) With one program everything is quick; with ten programs the computer crawls. (b) A single calculation without breaks takes too long.
= (a) more RAM (b) a higher clock speed (or a better program!)
:::

## How long is a wait?

Imagine that the CPU needs one *second* for one step. Then

| it waits for … | in reality about | if one step were 1 second |
| a register | 0.3 ns | 1 second |
| cache | 1 to 10 ns | some seconds |
| RAM | 100 ns | 5 minutes |
| SSD | 100,000 ns | 4 days |
| hard disk | 10,000,000 ns | 1 year |

*(1 ns = one billionth of a second.)* Now you understand why there is a cache.

And why not make everything from cache? Because fast memory is **expensive**. So we build a pyramid: a tiny bit of the very fast, a lot of the slow.

## RAM or ROM?

| | RAM | ROM |
| without power | empty | stays |
| can you write to it? | all the time | normally not |
| in it | open programs and data | the start program |
| size | many GB | small |

**Why do we need ROM?** When you press the button, RAM is empty. Where should the first instruction come from? From ROM. It checks the hardware and then loads the operating system.

## Three ways to store

| | How? | Good | Bad |
| **magnetic** (hard disk) | tiny magnets on a turning disk | cheap, very large | slow, does not like to be dropped |
| **solid state** (SSD, stick) | electric charge, no moving parts | fast, robust, silent | more expensive per GB |
| **optical** (DVD, Blu-ray) | a laser reads tiny pits | cheap to hand out | slow, small, scratches |

::: Choose for them
? (a) a laptop for travelers (b) 50 TB of old films in an archive (c) a sports camera
= (a) SSD (b) hard disks (c) a flash memory card: no moving parts that could break
:::

**Mix-up number one:** "My phone has 128 GB of memory." Mostly that means *storage*, not RAM. RAM has perhaps 8 GB. If you ask "What is it for?", you will never mix them up.

**Find out:** how much RAM has your computer, how large is its storage, how many cores does it have, and at how many GHz does it run? (On Windows: Task Manager → Performance. There you can also watch what happens to the RAM when you open 20 tabs.)
