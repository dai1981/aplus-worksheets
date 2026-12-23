## A picture is a table of numbers

The smallest Colouring by Numbers in the world: 8 by 6, and two colours.

!pixel 00011000 00111100 01111110 11111111 01111110 01100110 | A house, 48 pixels, 1 bit each

::: How big is the file?
8 × 6 × 1 = 48
48 ÷ 8 = 6
= 48 bits, or 6 bytes
:::

With **2 bits** per pixel you would have four codes: 00, 01, 10, 11, so four colours.

::: How many colours?
? a) 3 bits b) 4 bits c) 8 bits d) 24 bits
2 × 2 × 2 = 8
= a) 8 b) 16 c) 256 d) about 16.8 million: 256 each for red, green and blue
:::

::: Backwards
? A picture needs 20 colours. What colour depth?
4 bits: 16, too few. 5 bits: 32
= 5 bits
:::

## Two knobs, one file

- **Resolution**: more pixels → sharper
- **Colour depth**: more bits → smoother changes of colour

Both make the file bigger.

::: A phone photo
4,000 × 3,000 = 12,000,000 pixels
12,000,000 × 24 = 288,000,000 bits
288,000,000 ÷ 8 = 36,000,000 bytes
= 36 megabytes. On your phone it has perhaps 4 MB. The rest has been *compressed* away
:::

::: Halve the width, halve the height
? How much smaller does the file get?
2 × 2 = 4
= Only a quarter is left, not half!
:::

**Vector graphics** go another way: they do not store dots, but instructions ("circle, centre here, radius 40, red"). You can blow them up to the size of a bus. Good for logos, no good for photos.

## Sound: photographing the air

Sound is a wave. A microphone turns it into a voltage that goes up and down. The computer measures the height, again and again: that is **sampling**.

!draw 440 170 ; - 30,150 430,150 K 2 ; - 30,150 30,10 K 2 ; c B 3 "M30 90 C70 10 100 10 140 80 S210 160 250 100 S320 20 350 60 S400 130 430 100" ; o 30 90 5 R ; o 70 34 5 R ; o 110 36 5 R ; o 150 97 5 R ; o 190 134 5 R ; o 230 124 5 R ; o 270 74 5 R ; o 310 41 5 R ; o 350 60 5 R ; o 390 104 5 R ; t 234 166 "time" 12 ; t 60 14 "height" 12 | Each red dot is a sample. Between them the computer knows nothing.

- **Sample rate**: how many dots per second. On a CD 44,100 (44.1 kHz).
- **Sample resolution** (bit depth): how finely each height is measured. On a CD 16 bits, so 65,536 steps.

::: Three seconds of CD, one channel
44,100 × 16 × 3 = 2,116,800 bits
2,116,800 ÷ 8 = 264,600 bytes
= about 265 kilobytes. In stereo it is double
:::

::: Telephone quality
? 8,000 samples a second, 8 bits, one minute
8,000 × 8 × 60 = 3,840,000 bits
3,840,000 ÷ 8 = 480,000 bytes
= 480 KB. That’s why voices on the phone sound thin
:::

## Why precisely 44,100?

To catch a tone you need at least **two** dots per wave, one for the hill and one for the valley. Young ears can hear up to about 20,000 waves per second.

::: So how many samples do you need at least?
2 × 20,000 = 40,000
= 40,000, plus a little to spare
:::

If there are too few, a high tone can even appear as a quite different, lower one. You know the effect from films, in which the wheels of a coach seem to turn backwards.

## Check what you have understood

::: Which knob?
? a) The photo looks blocky. b) In the evening sky there are stripes instead of a smooth change. c) The cymbals sound dull. d) Quiet parts hiss.
= a) resolution b) colour depth c) sample rate d) sample resolution
:::

::: Always the same three questions
? A picture 640 × 480 with 256 colours. How many kilobytes? (1 KB = 1,000 bytes)
256 colours: 8 bits
640 × 480 × 8 = 2,457,600 bits
2,457,600 ÷ 8 = 307,200 bytes
= about 307 KB. *How many dots? How many bits each? Divide by 8.* It works for sound too
:::

**The trap in tests:** they give you the number of **colours**, and you multiply by that. You need the number of **bits**.
