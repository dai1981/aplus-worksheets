## Three translations

A computer keeps only numbers. So everything that we see or hear must first be translated.

| Thing | Is cut into | Each piece becomes |
| text | characters | a code: A = 65 |
| picture | pixels | a colour number |
| sound | samples | the height of the wave |

The finer you cut, the better it looks or sounds, and the more room it takes. That one sentence explains nearly every question in this unit.

## Letters: more than English

**ASCII** has 128 codes, enough for English. But *môre*, *tšhelete* and *ṱhoho* contain signs that it does not know. **Unicode** has a number for the letters of all the written languages of the world, and for emoji as well. If a message shows little boxes instead of ê or š, the two sides used different tables.

::: Continue the code
? A = 65. What is the code of G?
G is 6 places after A.
= 71
:::

Capital and small letters have *different* codes (a = 97). That is why a password notices the difference.

## Pictures: resolution and colour depth

**Resolution** says how many pixels there are: 1 920 × 1 080. **Colour depth** says how many bits each pixel may use: with 1 bit two colours, with 8 bits 256, with 24 bits more than 16 million.

::: How large, uncompressed?
? A logo has 100 × 80 pixels and 8 bits per pixel.
100 × 80 = 8 000 pixels, each 1 byte
= 8 000 bytes, that is 8 KB
:::

!pixel 0110 1111 1001 | 4 × 3 pixels, 1 bit each: 12 bits

If you enlarge a small picture in Word, no new pixels arrive. The old ones only grow: it becomes blocky. So look for a larger picture instead of dragging at the corner, and hold on to the *corner*, not the side, or everybody looks squashed.

## Sound: how often do you listen?

A microphone measures the wave many times per second. That is the **sample rate**: 44 100 Hz for music, 8 000 Hz is enough for a phone call. Each reading takes 16 bits or so.

::: More often
? You double the sample rate of a recording. What happens to the file size?
= It doubles, for there are twice as many readings.
:::

## What CAT asks and what it does not

In the theory paper you will hardly be asked to multiply pixels by bits. You *will* be asked things like these:

- Give a reason why the newsletter with twelve photos is 40 MB. (*high-resolution photos*)
- Name a way to make it smaller. (*compress pictures; lower the resolution*)
- Which file type should be used for a photo on a web page? (*JPEG*)

So learn the calculation once, to understand it, and practise the explanations often.

## Which ending?

| Ending | For | Note |
| .jpg | photos | small, loses a little |
| .png | logos, screenshots | loses nothing, can be transparent |
| .mp3 | music | small, loses a little |
| .wav | recording | large, everything there |
| .pdf | documents to be read | looks the same everywhere |

::: Choose
? The school badge must stand on a coloured background without a white box around it.
= PNG, for it can be transparent
:::

## In Word it takes three clicks

*Picture Format → Compress Pictures → E-mail (96 ppi)*, and off with the tick at *Apply only to this picture*. The file shrinks, the printed page suffers a little. Therefore keep the original in another folder.

## One photo, four sizes

Take one photo of your street. Save it four times: original, half the width, as PNG, and as JPEG with low quality. Put the four sizes in a table and the four pictures on one page. Show it to five people without saying which is which. From which size on do they notice the difference? You have just found out how much data you can save without anyone minding.
