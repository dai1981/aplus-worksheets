## What happens when you press the letter K?

1. The keyboard notices which switch is closed, and sends a **number**.
2. The **driver** translates it for the operating system.
3. The **operating system** knows which window is in front, and passes the number on.
4. The **word processor** puts a *k* into the text, which is in the **RAM**.
5. The **graphics chip** works out new dots.
6. The **screen** shows them.

All of that in less than a twentieth of a second. And everywhere hardware and software work hand in hand.

::: Mark H or S
? Which of the six (in bold) are hardware, which are software?
= hardware: RAM, graphics chip, screen (and the number comes from the keyboard); software: driver, operating system, word processor
:::

## The layers

!draw 440 176 ; r 90 8 260 36 L+K 6 ; r 70 50 300 36 Y+K 6 ; r 50 92 340 36 T+K 6 ; r 30 134 380 36 G+K 6 ; t 220 31 "you" 15 ; t 220 73 "apps: browser, game, editor" 15 ; t 220 115 "operating system and drivers" 15 ; t 220 157 "hardware" 15 W | Each layer talks only to its neighbours.

That’s why a game does not need to know which make of printer you have, and why you may buy a new mouse without rewriting your essay.

## What the operating system does all day

| Job | What would go wrong without it |
| shares out CPU time | one program would block all the others |
| shares out memory | two programs would write over each other’s data |
| looks after files | nobody would know where your homework lies |
| users and passwords | your sister could read everything |
| talks to devices | every app would need a driver for each printer |

::: Three programs, one worker
? Music, a download and an essay seem to run *at the same time*. How can one CPU core do that?
= It hops: a few thousandths of a second for each, in turn. For us it looks like "at the same time"
:::

## System, utility or application?

- **Application software**: you do something *with it*. (writing, drawing, playing)
- **System software**: it keeps the computer going. A **utility** does one housekeeping job: backup, virus scan, compressing.

::: Sort them
? a) Android b) a photo editor c) a backup program d) a chess app e) a printer driver
= application: b, d. system software: a, c (a utility), e
:::

## Storage: which for what?

| | Hard disk (magnetic) | SSD, memory stick (flash) | Blu-ray, DVD (optical) |
| moving parts | yes | no | yes |
| speed | medium | fast | slow |
| price per GB | low | higher | low, but little space |
| good for | big archives | laptops, phones | films, giving away |

::: Advise
? a) A reporter who cycles over cobbles with her laptop. b) A firm that must keep 40 years of security video.
= a) SSD: nothing in it can be shaken loose b) hard disks (or tape): a great deal of space for little money
:::

## Buying a laptop: read the label

> *Core i5, 3.4 GHz · 8 GB RAM · 256 GB SSD · 15.6"*

::: What means what?
= CPU and how often it ticks; the working memory; how much it can store; the size of the screen, in inches from corner to corner
:::

::: What should she take?
? Priya writes essays and streams films. Laptop A: 16 GB RAM, 256 GB SSD, £420. Laptop B: 8 GB RAM, 2 TB hard disk, £410.
= A. Streaming needs hardly any storage, and an SSD with more RAM feels quicker every day. B would be better for somebody with a huge collection of videos
:::

Don’t begin with the biggest number. Begin with the question: **What for?**

## A museum you can hear

At the National Museum of Computing in Milton Keynes stands the **Harwell Dekatron**, also called WITCH, built from 1949 to 1951. You can *see* it think: orange dots of light run round in little tubes. It needed five to ten seconds for a multiplication. But it could be left alone, and once went on calculating over the Christmas holidays, for ten days or so. It had hardware and a program, input and output: everything that is on this page.
