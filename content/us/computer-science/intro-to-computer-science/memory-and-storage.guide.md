## Why do we need so many kinds of memory?

Because nobody can build one that is fast, large, cheap, **and** keeps its content without power. Every kind is a compromise.

| | Speed | Typical size | Without power | Cost per GB |
| cache | the fastest | 10–60 MB | empty | extremely high |
| RAM | very fast | 8–32 GB | empty | some dollars |
| SSD | fast | 0.5–4 TB | stays | some cents |
| hard disk | slow | 1–20 TB | stays | 2 cents |
| tape | very slow | up to 18 TB and more | stays | less than 1 cent |

*Primary* storage: the CPU can get at it directly (cache, RAM, ROM). *Secondary* storage: everything must first be loaded into RAM.

## Virtual memory: when the desk is full

You have 8 GB of RAM and open programs that need 11 GB. Does the computer crash? No. The operating system moves the parts that you are not using onto the SSD, into a **swap file**. If you click on this program, they are fetched back, and others have to leave.

!flow RAM is full ; Unused pages go to the SSD ; You need them again ; Swap back: you wait | If the computer is busy only with swapping, it is called thrashing.

::: How bad is that?
? RAM needs 100 ns, the SSD 100,000 ns. How many times as slow is it?
100,000 ÷ 100
= 1,000 times. That is why a computer with too little RAM feels as if it had fallen asleep.
:::

::: What helps for good?
? (a) a larger SSD (b) more RAM (c) closing tabs (d) a faster CPU
= (b), and (c) at once and for free. (a) and (d) do not touch the cause.
:::

## Look inside the drives

**Hard disk (magnetic).** Disks spin 7,200 times per minute. A head flies above them, closer than the thickness of a hair by far, and turns tiny magnets around. To read something, the arm must first move there, and then you have to wait until the disk has turned.

::: How long for one turn?
? 7,200 turns per minute
7,200 ÷ 60 = 120 per second. 1 second ÷ 120 is about 0.0083 s
= 8.3 ms. On average you wait for half a turn: about 4 ms. In this time a CPU does more than 10 million steps!
:::

**SSD (solid state).** Electrons are locked up in tiny cells: a trap full of charge is a 0, an empty one a 1. Nothing moves, so nothing has to be waited for. The price: each cell can be written only some thousand times. The controller therefore spreads the writing evenly.

**Optical.** A laser shines on a track with tiny pits. A Blu-ray uses *blue* light: its wavelength is shorter, so the pits can be smaller, and 25 GB fit on it instead of the 4.7 GB of a DVD.

## Choose and justify

In an exam the name alone earns only half the points. Use these six words: **capacity, speed, portability, durability, reliability, cost.**

::: Four customers
? (a) A drone films during flight. (b) A TV station stores 40 years of programs. (c) A band wants to give away 500 copies of a song at a concert. (d) A student needs a fast laptop.
= (a) SD card: tiny, light, not bothered by shaking. (b) Tape: huge, cheapest per GB; that it is slow does not matter. (c) CD or a download code: pennies per piece. (d) SSD: starts in seconds, survives a fall.
:::

## The cloud: somebody else's hard disk

| For | Against |
| from everywhere, on each device | nothing works without internet |
| a backup is made for you | a monthly fee |
| easy to share | who can read along? In which country is it? |
| no drive to carry around | if the company closes … |

## Calculate the need

::: Security cameras
? 4 cameras record 24 hours a day with 2 megabits per second each. The recordings are kept for 30 days. How many TB?
Per camera and second: 2 Mb ÷ 8 = 0.25 MB
Per day: 0.25 × 86,400 = 21,600 MB = 21.6 GB
4 cameras, 30 days: 21.6 × 4 × 30 = 2,592 GB
= about 2.6 TB. A 4 TB hard disk is enough, with some room to spare.
:::

*Always plan a reserve:* 10% to 20%, also because an SSD that is full to the brim becomes slow.

## Backup: 3 – 2 – 1

- **3** copies of everything important
- on **2** different kinds of media
- **1** of them in another place

Why in another place? Fire, water, and thieves do not take only the laptop, but also the stick that is lying next to it.

::: Is that a backup?
? "I have moved my photos from my phone to the hard disk."
How many copies are there now?
= One! *Moved* is not copied. If the disk breaks, all is gone.
:::

**Do the math for yourself:** how many GB do your photos and videos take? How fast does that grow per year? When will your phone be full? And if it fell into the lake today, what would you still have?
