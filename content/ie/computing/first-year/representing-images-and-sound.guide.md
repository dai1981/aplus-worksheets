## A picture you could knit

A jumper with a pattern begins as a squared chart: one square, one stitch, one colour. A knitter who follows the chart row by row gets the picture back. A computer does the same. Its squares are called **pixels**, and the chart is a row of numbers.

!pixel 01010 11111 11111 01110 00100 | 1 = dark, 0 = white. The rows are 01010, 11111, 11111, 01110, 00100.

This heart has 5 × 5 = 25 pixels and only two colours. One bit for each pixel is enough, so it takes 25 bits.

## More colours, more bits

With **one** bit you can say two things. With two bits you have 00, 01, 10 and 11, which is four. Every extra bit doubles the choice. The number of bits for each pixel is the **colour depth**.

| Bits per pixel | 1 | 2 | 3 | 4 | 8 | 24 |
| Colours | 2 | 4 | 8 | 16 | 256 | about 16.8 million |

Questions often turn this round: *How many bits for 50 colours?* Five bits give 32, which is too few. Six give 64. The answer is **6**, and some patterns stay unused.

## How big is the file?

> width × height × colour depth = size in **bits**

::: A crest for the school website
? 60 × 40 pixels, 8 bits for each pixel. How many bytes?
60 × 40 = 2,400 pixels
2,400 × 8 = 19,200 bits
19,200 ÷ 8 = 2,400
= 2,400 bytes. With 8 bits a pixel, each pixel is one byte.
:::

Look at what happens when you double the width *and* the height: four times the pixels, four times the file.

## What about sound?

A sound is a wave in the air, and a wave has no steps. The computer measures the height of the wave thousands of times a second and writes the numbers down. Each measurement is a **sample**.

!draw 420 150 ; c B 3 "M20 75 C 62 -4 128 -4 170 75 C 212 154 278 154 320 75" ; o 20 75 5 R ; o 52 34 5 R ; o 95 16 5 R ; o 138 34 5 R ; o 170 75 5 R ; o 202 116 5 R ; o 245 134 5 R ; o 288 116 5 R ; o 320 75 5 R ; t 330 24 "blue: the wave" 13 B ; t 330 44 "red: the samples" 13 R | The computer keeps only the red dots.

If the dots are far apart, quick wiggles between them are lost, and those are the high notes. A telephone was made for voices and takes 8,000 samples a second. A CD takes 44,100. Put a tin whistle through an old phone line and it sounds dull for exactly this reason.

> samples per second × bits per sample × seconds = size in **bits**

::: A short jingle
? 8,000 samples a second, 16 bits each, 5 seconds. How many bytes?
8,000 × 16 = 128,000 bits for one second
128,000 × 5 = 640,000 bits
640,000 ÷ 8 = 80,000
= 80,000 bytes, or 80 kB
:::

## Quality costs space

| You raise | The result is | The file gets |
| the number of pixels | sharper when you zoom in | bigger |
| the colour depth | smoother skies and faces | bigger |
| the sample rate | clearer high notes | bigger |
| the length of the recording | not better, only longer | bigger |

So the best setting is not the highest one. A picture that is shown as small as a stamp does not need the pixels of a poster, and a page full of huge photos is slow to load for somebody with a weak signal.

## Careful here

- **Colours are not bits.** An image with 16 colours has a colour depth of 4, not 16.
- **Bits or bytes?** The formula gives bits. Divide by 8 only if the question asks for bytes.
- **One minute is 60.** Turn minutes into seconds before you multiply.

## Make one

Draw an 8 × 8 icon on squared paper, for a goal, a boat or a cat. Write it as eight rows of bits and give only the numbers to a friend. If the friend can draw your picture, you have sent an image exactly as a computer would. Learning outcome 2.7 of the Coding short course is about just this.

## Check yourself

1. An image has 6 bits for each pixel. How many colours can it have?
2. 20 × 30 pixels with 4 bits each: how many bytes?
3. You halve the sample rate. What happens to the size of the file?

*Answers: 1. 64. 2. 600 × 4 = 2,400 bits, and 2,400 ÷ 8 = 300 bytes. 3. It is halved too.*
