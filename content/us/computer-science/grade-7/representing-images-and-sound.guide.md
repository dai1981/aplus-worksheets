## A picture is a table of numbers

Cut a picture into tiny squares, and write down a number for each color. These squares are called **pixels**.

!pixel 00100100 01111110 11011011 11111111 01111110 00100100 01000010 10000001 | 8 × 8 pixels with 1 bit each: 0 is white, 1 is black. That is 64 bits.

More colors need more bits per pixel: the **color depth**.

| Bits per pixel | Colors | |
| 1 | 2 | black and white |
| 2 | 4 | |
| 4 | 16 | |
| 8 | 256 | |
| 24 | about 16.7 million | photos: 8 bits each for red, green, blue |

The rule is colors = 2^bits. **One bit more doubles the number of colors.** It does not double the file.

::: Backward
? A picture has 10 different colors. How many bits per pixel does it need?
3 bits: 8 colors, too few. 4 bits: 16 colors, enough.
= 4 (Six patterns stay unused.)
:::

## How large is the picture file?

bits = width × height × color depth. Then ÷ 8 for bytes.

::: Step by step
? 200 × 100 pixels, 16 colors. How many kB (1 kB = 1,000 bytes)?
16 colors → 4 bits
200 × 100 = 20,000 pixels
20,000 × 4 = 80,000 bits
80,000 ÷ 8 = 10,000 bytes
= 10 kB. The trap was to calculate with 16 instead of 4!
:::

Double the width *and* the height: four times as many pixels, and four times the file.

| You raise … | It looks … | The file … |
| the resolution (more pixels) | sharper, finer details | grows |
| the color depth | with softer changes of color | grows |

**Zooming in** adds no information. The computer only draws bigger squares. In the movies they shout "Enhance!" and suddenly you can read the license plate. That does not work: what was never stored cannot be shown.

## Sound: measuring a wave

Sound makes the air tremble. The microphone turns that into a wave of voltage. But a computer cannot store a smooth line. So it measures the height again and again and writes down the numbers. Each measurement is a **sample**.

!draw 360 170 ; - 24,140 345,140 K 1.5 ; - 24,15 24,140 K 1.5 ; c B 2.5 "M24 80 L32 65 L40 51 L48 40 L56 32 L64 30 L72 32 L80 40 L88 51 L96 65 L104 80 L112 95 L120 109 L128 120 L136 128 L144 130 L152 128 L160 120 L168 109 L176 95 L184 80 L192 65 L200 51 L208 40 L216 32 L224 30 L232 32 L240 40 L248 51 L256 65 L264 80 L272 95 L280 109 L288 120 L296 128 L304 130 L312 128 L320 120 L328 109 L336 95 L344 80" ; - 44,140 44,45 O 2 ; o 44 45 3.5 #d98a1f ; - 84,140 84,45 O 2 ; o 84 45 3.5 #d98a1f ; - 124,140 124,115 O 2 ; o 124 115 3.5 #d98a1f ; - 164,140 164,115 O 2 ; o 164 115 3.5 #d98a1f ; - 204,140 204,45 O 2 ; o 204 45 3.5 #d98a1f ; - 244,140 244,45 O 2 ; o 244 45 3.5 #d98a1f ; - 284,140 284,115 O 2 ; o 284 115 3.5 #d98a1f ; - 324,140 324,115 O 2 ; o 324 115 3.5 #d98a1f ; t 190 160 "time" 13 ; t 60 12 "loudness" 13 | Blue: the real wave. Orange: the samples. Between them the computer knows nothing.

- **Sample rate:** how many samples per second, in hertz (Hz). CD: 44,100 Hz.
- **Bit depth:** how many bits for each sample. CD: 16 bits, that is 65,536 steps of height.

The sample rate must be a little more than twice as high as the highest tone. People can hear up to about 20,000 Hz. So now you know where the strange number 44,100 comes from!

::: How large is the sound?
? 8,000 Hz, 8 bits, 30 seconds, one channel (mono)
8,000 × 8 × 30 = 1,920,000 bits
1,920,000 ÷ 8 = 240,000 bytes
= 240 kB. In **stereo** there are two channels: 480 kB.
:::

## Two formulas, one idea

*How many things* × *bits for each thing*.

| | how many things | bits for each |
| picture | width × height | color depth |
| sound | rate × seconds | bit depth |
| text | characters | 7 or 8 (or more) |

::: Which change makes the file smaller?
? A sound file is too large. Name three ways, and what each one costs.
= Lower rate: high tones are lost, it sounds dull. Fewer bits: it hisses. Mono: no left and right. (Or compress it. That comes in grade 8.)
:::

## Mistakes that cost points

- **Bits or bytes?** After the multiplication you have *bits*. Read the question: what does it want?
- **Colors instead of bits.** 256 colors → 8, not 256.
- **Minutes instead of seconds.** 2 minutes are 120 seconds.

## Be the camera

Take graph paper and lay it over a simple drawing. Color each square black if more than half of it is covered. Do it with large squares and then with small ones. Then dictate the zeros and ones to a friend on the phone. Which picture arrived better? And which one took longer to dictate?
