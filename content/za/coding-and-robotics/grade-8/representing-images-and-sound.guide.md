## A picture made of beads

Look closely at a beaded necklace: from far away a zigzag, close up single beads. A digital picture is the same. The beads are called **pixels**, and for each one the computer notes a number: the colour.

!pixel 00100 01110 11111 01110 00100 | 5 × 5 beads, one bit each: 25 bits

With one bit per pixel there are only two colours. For more colours each bead needs more bits:

| Bits per pixel | Colours |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 8 | 256 |

This number of bits is called **colour depth**. Each further bit *doubles* the colours.

::: Which depth?
? A necklace has six colours. How many bits does each bead need at least?
2 bits: 4 colours, not enough. 3 bits: 8 colours.
= 3 bits
:::

## The size of a picture

**width × height × colour depth**, and the result is in *bits*. Divide by 8 and you have bytes.

::: Step by step
? 40 × 30 pixels, 4 bits per pixel
40 × 30 = 1 200 pixels; 1 200 × 4 = 4 800 bits; 4 800 ÷ 8 = 600
= 600 bytes
:::

If you double width *and* height, there are four times as many pixels. This surprises almost everyone the first time.

## The face of a robot

Many small robots have a screen of 16 × 8 or 5 × 5 LEDs. You design an eye, a heart, an arrow as ones and zeros and send it off. A camera on a line follower does the opposite: it *receives* pixels and looks for the dark ones. For this a small, coarse picture is **better**, because it is calculated faster. The best resolution is not always the highest.

::: One picture on the display
? A 16 × 8 display has 1 bit per LED. How many bytes is one picture?
16 × 8 = 128 bits; ÷ 8
= 16 bytes
:::

## Sound: a wave turned into numbers

Sound is air that trembles. A microphone measures the trembling at very short intervals. Each measurement is a **sample**. *How often* per second is the **sample rate** (in Hz), *how exactly* is the **sample resolution** (in bits).

**sample rate × bits × seconds** = size in bits.

::: Three seconds of “Sawubona”
? 8 000 samples per second, 8 bits, 3 seconds
8 000 × 8 × 3 = 192 000 bits; ÷ 8
= 24 000 bytes, that is 24 KB
:::

Too few samples, and a flute sounds like a robot. Think of a film with only five pictures a second: you see *that* somebody is dancing, but no longer how.

## Bits or bytes? Read the last word

Many a question with the right calculation is lost because the answer was wanted in the other unit. So underline the unit before you begin. And 1 000 bytes are 1 KB, 1 000 KB are 1 MB.

::: The memory card
? A drone photo needs 5 MB. How many fit on a card of 4 GB? (1 GB = 1 000 MB)
4 000 ÷ 5
= 800
:::

## What a wave looks like

Many free programs for sound show the wave. Say *“Sss”*, then *“Aaa”*, then clap. The S is like grass, the A like a row of hills, the clap a single thorn. A robot that is to react to clapping therefore looks for a sudden high number after quiet ones. Now you know how to program it.

## A blanket for the class

Everybody gets a grid of 8 × 8 and three colours. Design a square that says something about your home: a mountain, a taxi sign, a letter. Beside it write the code table (00 = …, 01 = …, 10 = …) and the whole picture as a row of bits. Exchange **only the bits and the table**. The other person draws the picture from them without having seen it. Then lay the original and the copy side by side, and join all the squares into one large blanket on the wall. How many bytes is it altogether?
