## A photo of Taranaki, very close

Zoom into a photo until you see squares. There is no mountain any more. There are only numbers. A **bitmap** says for every square, or **pixel**, which colour it has.

!pixel 00011000 00111100 01111110 11111111 | One bit per pixel: 0 white, 1 black

::: How much memory?
? This picture is 8 wide and 4 high, with 1 bit for each pixel.
= 8 × 4 × 1 = 32 bits, which is 4 bytes
:::

## More bits, more colours

| Bits per pixel | Colours |
| 1 | 2 |
| 2 | 4 |
| 4 | 16 |
| 8 | 256 |
| 24 | about 16.7 million |

Each bit more **doubles** the colours.

::: The trap
? A picture with 16 colours is 100 × 50. Hana works out 100 × 50 × 16. What is wrong?
= 16 is the number of colours. The **colour depth** is 4 bits, because 2 × 2 × 2 × 2 = 16. So 100 × 50 × 4 = 20 000 bits, or 2500 bytes
? And how many bits do 100 colours need?
= 6 bits give 64, which is too few. 7 bits give 128. So 7
:::

## Bigger in both directions

::: Twice as good?
? You double the width **and** the height. What happens to the file?
= 2 × 2 = 4 times as big. With three times each, 9 times
:::

A phone photo has about 12 million pixels. With 24 bits each that is 36 million bytes. In your gallery it says 3 or 4 MB. Where is the rest? Squeezed out: JPEG leaves out what the eye hardly notices.

## Pictures without pixels

A logo can also be stored as instructions: *circle, here, this big, green*. That is a **vector graphic**. You can put it on a pen or on the side of a ferry, and it stays sharp.

::: Which kind?
? *A photo of your dog.* / *A road sign.* / *The koru on your team's shirts.*
= Bitmap. Vector. Vector, so that the printer can make it any size
:::

## Catching sound

Sound is a wave of air. The computer measures it again and again, like somebody who writes down the height of the tide, only much faster.

!trend 0 5 15 0:7 1:11 2:14 3:12 4:8 5:3 6:1 7:4 | Eight measurements of one wave

- **sample rate**: how many measurements a second (CD: 44 100)
- **resolution**: how many bits for each (CD: 16)

::: Ten seconds of bellbird
? 20 000 samples a second, 16 bits, 10 seconds, one microphone.
= 20 000 × 16 × 10 = 3 200 000 bits = 400 000 bytes, or 400 kB
? In stereo?
= Twice that, 800 kB
:::

## Too few measurements

If you measure the tide only every twelve hours, you think the sea is flat. With sound it is the same: whoever measures too seldom misses the high notes. You need **more than two** samples for each wiggle. People hear up to about 20 000 wiggles a second. That is why it is 44 100.

::: What suffers?
? You store a phone message with 8000 samples a second. Whose voice sounds odd: Koro's deep one or your little sister's?
= Your sister's. Everything above 4000 is lost, and *s* and *f* live up there
:::

## At home

Take the same photo in the lowest and in the highest quality. Compare the file sizes and then the pictures: first at normal size, then very big. When is the small one good enough? For a message, for a poster?

## Try it yourself

Draw a picture on 8 × 8 squares in four colours. Write down a table (00 = white, 01 = …) and give only the bits to a friend. How many bits is it altogether? What does your friend have to know besides the bits?
