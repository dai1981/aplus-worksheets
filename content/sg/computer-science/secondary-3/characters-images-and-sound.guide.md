## Everything in a chat is a number

You send your friend "ok", a photo of your chicken rice and a voice message of four seconds. Your handphone cannot store a letter, a colour or a voice. It stores numbers, in binary. This unit is about how the three are turned into numbers.

**What the syllabus asks:** for the SEC paper K349 you need characters in 8-bit extended ASCII. Images and sound are not in the list any more. They are here because they show the same idea at work, and because polytechnic and JC courses take them up again. If your exam is near, spend your time on the first part.

## Letters: a table everybody agreed on

ASCII gives each character a code. Remember three of them and count from there.

| Character | Code |
| 0 | 48 |
| A | 65 |
| a | 97 |

::: What is the code for "G"?
? A is 65.
A B C D E F G: six steps after A
65 + 6 = 71
= 71, or 01000111 in binary
:::

Do not count A as the first step. G is the 7th letter but only 6 steps away. The same slip gives 72 instead of 71 in many scripts.

A capital and its small letter are always 32 apart: G is 71, g is 103. In binary only one bit changes, the one worth 32.

!bits 01000111 | G = 71
!bits 01100111 | g = 103: only the bit for 32 is different

The first version of ASCII had 7 bits, enough for 128 characters. **Extended ASCII** uses the full byte, which gives 256. One character, one byte: "Merlion" needs 7 bytes, and a space counts as well.

But 256 codes cannot hold 新加坡 or சிங்கப்பூர். **Unicode** has room for all the scripts on a Singapore road sign and for emoji too. The price is space: most Chinese characters take 3 bytes in the usual form, UTF-8.

```py
print(ord("G"), chr(103))
print("4" + "4", 4 + 4)
print(len("新加坡".encode("utf-8")))
---
71 g
44 8
9
```

The second line shows why "4" and 4 are different things. "4" is a character with the code 52.

## Pictures: one number for each square

A picture is cut into small squares, the pixels. Each pixel gets one number for its colour. The **colour depth** says how many bits that number has.

!pixel 01100110 11111111 11111111 01111110 00111100 00011000 | 1 bit for each pixel: 8 × 6 = 48 bits

With 2 bits you have 4 colours, with 8 bits 256. One more bit always *doubles* the number of colours.

::: How big is it?
? An icon has 64 × 64 pixels with 8 bits each.
64 × 64 = 4096 pixels
4096 × 8 = 32 768 bits
32 768 ÷ 8 = 4096 bytes
= 4096 bytes, or 4 KiB
:::

If the question says "256 colours", do not multiply by 256. Ask first how many bits give 256 colours. It is 8.

## Sound: a list of heights

A microphone measures the height of the wave many thousand times a second. Each measurement is a **sample**. Two things decide the quality:

- the **sample rate**: how many samples in one second, for example 44 100
- the **sample resolution**: how many bits for each sample, for example 16

::: A voice message
? 4 seconds, 8000 samples a second, 8 bits each.
4 × 8000 = 32 000 samples
32 000 × 8 = 256 000 bits
256 000 ÷ 8 = 32 000 bytes
= 32 000 bytes, or 32 kB
:::

That is why a voice call sounds thinner than a song. It uses fewer samples on purpose, so that the file stays small.

## The three formulas are one formula

Look again. Each time you count **how many things** there are and multiply by **bits for each thing**.

| Data | Things | Bits for each |
| text | characters | 8 |
| image | width × height | colour depth |
| sound | rate × seconds | resolution |

The result is in bits. Dividing by 8 comes last, and only when the question asks for bytes. Underline the word *bits* or *bytes* before you start.

## Try it

1. Write your name in ASCII codes, then in binary.
2. Take the same photo twice, once at the highest and once at the lowest setting of the camera. Compare the sizes. Could you tell the two apart on the screen?
