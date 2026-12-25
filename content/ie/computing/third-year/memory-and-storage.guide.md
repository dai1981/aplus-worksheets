## Why not one kind for everything?

The ideal memory would be fast, huge, cheap and would never forget. Nobody has built it. So every computer has several kinds and hands the data from one to the next.

!draw 460 190 ; p H+G 230,10 285,60 175,60 ; p H+G 170,66 290,66 325,106 135,106 ; p H+G 130,112 330,112 370,152 90,152 ; t 230 48 "cache" 13 K ; t 230 91 "RAM" 15 K ; t 230 137 "SSD, hard disk, cards" 14 K ; t 60 40 "fast, dear, small" 12 K ; t 400 180 "slow, cheap, large" 12 K | The further down, the more fits in and the longer you wait.

The line between the second and the third layer matters most. Above it is **primary** storage, which the CPU reaches directly. Below is **secondary** storage, which survives without electricity.

## Volatile: a word from chemistry

*Volatile* means that it evaporates. RAM and cache do that when the power goes. **ROM** does not: it holds the short program that wakes the computer up, checks the parts and calls the operating system from the disk. This is called *booting*, after the man who pulled himself up by his own bootstraps.

::: Why both?
? Why does a computer need RAM *and* ROM?
At the moment of switching on, RAM is empty.
Without instructions the CPU could not even look for the disk.
ROM has them ready, but it cannot be written to while you work.
= ROM to start, RAM to work.
:::

## The emergency table

If RAM is full, the operating system puts aside the pages that have not been used for longest, on the SSD or the hard disk. The program does not notice. **Virtual memory** is a clever pretence, not a chip.

But a disk is much slower than RAM. If the computer has to fetch and carry all the time, it does little else. You hear a hard disk rattle, and the mouse jerks.

Careful with the word: virtual memory *lies on* secondary storage and is *used like* RAM.

## Three ways to write a 1

| | Magnetic | Optical | Solid state |
| How? | tiny magnets, north or south | pits in a disc, read by laser | electrons locked in cells |
| Examples | hard disk, tape | CD, DVD, Blu-ray | SSD, USB stick, SD card |
| Moving parts | yes | the disc turns | none |
| Good at | much space for little money | cheap to post and to sell | speed, knocks do no harm |
| Weak at | falls and dust | little space, slow | dearer, and cells wear out |

Tape sounds like a museum. Yet large firms, film archives and research centres still back up on it. It is cheap, lasts for decades, and a tape in a cupboard cannot be hacked. Its weakness: to reach the end you have to wind.

## Choose with six words

**Capacity, speed, portability, durability, reliability, cost.** A question about storage wants two or three of these *that fit the case*.

> *A diver films seals off Great Blasket Island. Which storage goes in the camera?*

“An SD card, because it is good” gets nothing. Better: *An SD card, because it has no moving parts and so survives being knocked against a rock (durability), and it is small enough for the housing (portability).*

And when she is home? The films fill 4 TB a year. For working she uses an SSD, because cutting film needs speed. For keeping she uses two hard disks, because they cost less per terabyte. One of them lies at her sister’s. If the house burns down, the seals survive.

## Sums

::: How many fit?
? A 256 GB card, films of 800 MB each
256 GB = 256,000 MB
256,000 ÷ 800 = 320
= 320 films, in practice a few less, since the card needs some room for its own list of contents
:::

Always bring both numbers to the same unit first. Then the bigger number goes on the left of the division sign, and an answer such as 0.003 films tells you that you turned it round.

## Check yourself

1. Which of these are primary storage: cache, SSD, ROM, DVD, RAM?
2. A firm wants to keep 300 TB for ten years as cheaply as possible and will seldom look at it. What do you suggest?
3. Someone says: “I bought more virtual memory in the shop.” What did they really buy, or what have they misunderstood?

*Answers: 1. Cache, ROM and RAM. 2. Magnetic tape. 3. Virtual memory is not a thing you can buy. It is a part of the disk. Perhaps they bought RAM.*
