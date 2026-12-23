## Three formulas, one idea

*How many pieces? How many bits for each? Multiply.*

| | Pieces | Bits for each |
| text | number of characters | bits per character |
| image | width × height | colour depth |
| sound | sample rate × seconds | bit depth |

At the end: ÷ 8 for bytes, ÷ 1,000 for KB, ÷ 1,000 for MB.

## Text

::: A text message
? 160 characters, 7-bit ASCII. How many bytes?
160 × 7 = 1,120 bits
1,120 ÷ 8 = 140
= 140 bytes. That was the size of one SMS, and why a text message had room for exactly 160 letters. The first one ever said "Merry Christmas", and arrived on a phone in Berkshire in December 1992
:::

::: Next, please
? The code for "D" is 68. What is it for "H"? For "d"?
D, E, F, G, H: 4 steps
= 72, and 68 + 32 = 100. In the exam they give you one code; you count on from there
:::

**ASCII or Unicode?** *Unicode needs more bits per character, so files are larger. But it can show far more characters: many alphabets, and symbols.* That sentence answers nine questions out of ten.

## Images

::: Without a calculator
? 300 × 200 pixels, 16 colours. In kilobytes?
16 colours: 4 bits
300 × 200 = 60,000
60,000 × 4 = 240,000 bits
240,000 ÷ 8 = 30,000 bytes
= 30 KB. Tip: divide by 8 *early*, if a factor can take it: 200 ÷ 8 = 25
:::

::: Backwards
? A picture of 100 × 80 pixels takes up 3,000 bytes. How many colours can it have?
3,000 × 8 = 24,000 bits
100 × 80 = 8,000 pixels
24,000 ÷ 8,000 = 3
= 3 bits per pixel, so 8 colours
:::

**Metadata** is data about the data: width, height, colour depth; often the date, the camera and even the *place*. Without width and height the computer wouldn’t know where a row ends!

::: The same bits, two pictures
? 111100001111 as 4 wide and as 6 wide
As 4 wide: 1111 / 0000 / 1111. As 6 wide: 111100 / 001111
= Three stripes, or two steps. That’s why it needs the metadata
:::

::: Think of your privacy
? You put a photo from your bedroom online. What may it give away?
= The coordinates of your home. Many sites strip them out, but not all
:::

## Sound

::: Half a minute of music
? 40 kHz, 16 bits, 30 seconds, in MB
40,000 × 16 × 30 = 19,200,000 bits
19,200,000 ÷ 8 = 2,400,000 bytes
= 2.4 MB (in mono)
:::

!draw 440 150 ; - 20,130 210,130 K 2 ; - 20,130 20,16 K 2 ; - 240,130 430,130 K 2 ; - 240,130 240,16 K 2 ; c K 1.5 "M20 100 C60 -10 90 10 115 70 S170 140 205 50" ; c K 1.5 "M240 100 C280 -10 310 10 335 70 S390 140 425 50" ; - 20,100 80,100 R 3 ; - 80,100 80,28 R 3 ; - 80,28 140,28 R 3 ; - 140,28 140,106 R 3 ; - 140,106 205,106 R 3 ; - 240,100 260,100 B 3 ; - 260,100 260,52 B 3 ; - 260,52 280,52 B 3 ; - 280,52 280,27 B 3 ; - 280,27 300,27 B 3 ; - 300,27 320,27 B 3 ; - 320,27 320,42 B 3 ; - 320,42 340,42 B 3 ; - 340,42 340,82 B 3 ; - 340,82 360,82 B 3 ; - 360,82 360,106 B 3 ; - 360,106 380,106 B 3 ; - 380,106 380,104 B 3 ; - 380,104 400,104 B 3 ; - 400,104 400,82 B 3 ; - 400,82 425,82 B 3 ; t 115 146 "few samples" 13 ; t 335 146 "many samples" 13 | Thin black line: the real wave. The more often you measure, the closer the steps come to it.

::: What happens if …
? a) the sample rate is doubled b) the sample resolution is doubled c) both?
= The file gets a) twice as big b) twice as big c) four times as big. The sound comes closer to the original each time
:::

## Writing an answer worth 4 marks

> *Explain the effect of increasing the colour depth of an image.*

**Point → because → so.**

::: Compare
? A: "It looks better and is bigger." B: "Each pixel is stored with more bits, **so** more different colours can be represented, and the image is closer to the original. **Because** there are more bits per pixel, the file size increases."
= A: 2 marks at best. B: full marks. It has nothing cleverer in it, just the reasons
:::

::: Find the slip in this working
? *256 colours, 100 × 100: 100 × 100 × 256 = 2,560,000 bits*
= 256 is the number of *colours*. It should be 8 bits: 80,000
:::
