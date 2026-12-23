## A computer made of people

Six children, a stack of cards with numbers from 0 to 9, a blackboard. On the cards there is this:

| Address | Contents |
| 0 | LOAD 6 |
| 1 | ADD 7 |
| 2 | STORE 8 |
| 3 | STOP |
| 6 | 15 |
| 7 | 27 |
| 8 | (empty) |

One child is the **program counter** and calls out: "Zero!" A second runs and **fetches** card 0. A third reads it and understands: "LOAD 6: get what is on card 6" (**decode**). A fourth does so and writes 15 on the board (**execute**). And the counter calls: "One!"

::: Play it to the end
? What is on the board after each step, and what on card 8?
LOAD 6: 15
ADD 7: 15 + 27 = 42
STORE 8: 42 is copied to card 8
= 42 on card 8
:::

You have just seen the most important idea in computing: **programs and data lie in the same memory.** To the runner a card is a card. "ADD 7" is just as much a number as 27. That is why a computer that yesterday was a typewriter can be a flight simulator today, without anyone having to turn a screw.

In Manchester, on 21 June 1948, a machine nicknamed the **Baby** was the first ever to run a program from its own electronic memory: 17 instructions, 52 minutes, 128 bytes of memory.

## Three parts of the CPU

- **Control unit** (CU): the conductor. Fetches, decodes, gives the others their cue.
- **Arithmetic logic unit** (ALU): calculates and compares.
- **Registers**: tiny boxes *inside* the CPU, just for the moment.

::: Who does it?
? a) works out 8 > 5 b) knows which instruction comes next c) decides that "ADD" means adding
= a) ALU b) the program counter, a register c) control unit
:::

## The memory pyramid

!draw 440 210 ; p R+K 220,8 262,50 178,50 ; p Y+K 176,54 264,54 306,96 134,96 ; p T+K 130,100 310,100 352,142 88,142 ; p L+K 84,146 356,146 398,188 42,188 ; t 220 40 "registers" 11 W ; t 220 80 "cache" 15 ; t 220 126 "RAM" 16 ; t 220 172 "SSD or hard disk" 16 ; t 40 30 "fast, small" 13 ; t 52 206 "slow, big" 13 | The higher, the faster, the dearer and the smaller

If a CPU tick were a whole **second**, you would have to wait as long as this:

| Memory | Waiting time |
| cache | a few seconds |
| RAM | about 4 minutes |
| SSD | a day or two |
| hard disk | about 4 months |

::: Think
? Why does a computer have a cache?
= So that it doesn’t have to go for a 4-minute walk for each number. What it has just needed it will probably need again
:::

## RAM and ROM

| | RAM | ROM |
| can be written to | yes, all the time | no (or hardly ever) |
| after switching off | empty | still there |
| what is in it | open programs and their data | the start-up program |

::: Why does a computer need ROM at all?
? When you switch it on, RAM is empty. Where does the first instruction come from?
= Out of the ROM. It says how to find the operating system on the disk and get it into RAM: **booting**. The word comes from the idea of pulling yourself up by your own bootstraps
:::

## Faster, but how?

- **Clock speed**: 3 GHz = 3,000,000,000 ticks per second
- **Cores**: several CPUs in one. Four cooks!
- **Cache**: fewer walks

::: Do four cores make it four times as fast?
? Four cooks for one boiled egg?
= No. Only what can be divided gets faster: many pictures in a video, many visitors on a server. One long chain of steps stays with one cook
:::

::: How many?
? A CPU with 3.2 GHz does, say, one instruction per tick. How many does it manage while your eye blinks (a tenth of a second)?
3,200,000,000 ÷ 10 = 320,000,000
= 320 million
:::

## Virtual memory: when the desk is full

If there is no more room in RAM, the operating system puts things that are not needed just now onto the disk. That saves the day, but fetching them back takes long. The computer stutters.

::: Give advice
? "My laptop is slow when I have many tabs open. Do I need a bigger hard disk?"
= No: more **RAM**, or fewer tabs. A bigger disk is a bigger larder, not a bigger worktop
:::

## Test yourself: tell it as a story

::: Fetch, decode, execute with the right words
= The **program counter** holds the address of the next instruction. This is fetched from **RAM** (or cache) into the CPU, and the counter goes up by one. The **control unit** decodes it. It is executed, if need be by the **ALU**. Then all over again, thousands of millions of times a second
:::
