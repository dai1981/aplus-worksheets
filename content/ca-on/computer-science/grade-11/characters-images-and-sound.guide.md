## How do you store ᓄᓇᕗᑦ?

That is the word *Nunavut* in Inuktitut syllabics. The first computers couldn’t have written it, and they had trouble even with *Québec*. A character set is a list that says which number stands for which character. If a character isn’t on the list, it doesn’t exist for the computer.

| Set | How many characters? | Enough for |
| ASCII, 7 bits | 128 | plain English |
| extended ASCII, 8 bits | 256 | é, ç and è as well |
| Unicode | over 150 000 today | every script in use, syllabics and emoji |

```py
print(ord("A"), ord("a"), chr(66))
print(ord("é"), ord("ᓄ"))
print("a" > "Z")
---
65 97 B
233 5316
True
```

The third line surprises people: "a" is *larger* than "Z", because 97 is larger than 90. So a list with small and capital letters sorts oddly unless you change everything to lower case first.

A fact worth remembering: a capital letter and its small letter are always 32 apart.

## Images: count the squares

An image is a grid. **Colour depth** is the number of bits for one pixel, and it decides how many colours are possible.

| Bits per pixel | Colours | Good for |
| 1 | 2 | a scanned contract |
| 4 | 16 | a simple logo |
| 8 | 256 | a weather map |
| 24 | more than 16 million | photos |

Each extra bit **doubles** the number of colours. It doesn’t add two.

!pixel 0010100 0111110 1111111 1111111 0111110 0011100 0001000 | 7 × 7 pixels with 1 bit each: 49 bits

::: How large is the file?
? A picture of 1200 × 800 pixels with 24 bits each, not compressed
1200 × 800 = 960000 pixels
960000 × 24 = 23040000 bits
23040000 ÷ 8 = 2880000 bytes
= 2.88 MB
:::

The most common mistake is to multiply by the *number of colours*. If a question says “16 colours”, find the bits first: 16 = 2 × 2 × 2 × 2, so 4 bits.

Files also contain **metadata**: width, height, depth, often the date, the camera and sometimes the place where the picture was taken. Think of that before you post a photo of your new bike in front of your home.

## Sound: measure the wave again and again

A microphone turns sound into a voltage that rises and falls. The computer measures it many thousand times a second and writes down each value.

!graph 5 40 1:20 2:32 3:38 4:35 5:22 6:9 7:3 8:11 | Eight samples of one wave. The computer keeps only these numbers.

| Setting | What it means | If you raise it |
| sample rate | how many measurements in a second | high notes are kept, the file grows |
| bit depth | how finely each one is written down | less hiss, the file grows |
| channels | mono 1, stereo 2 | the file doubles |

::: A minute of the choir
? 44100 samples a second, 16 bits, stereo, 60 seconds
44100 × 16 × 2 = 1411200 bits a second
× 60 = 84672000 bits
÷ 8 = 10584000 bytes
= About 10.6 MB
:::

Why 44 100? To catch a tone you have to measure more than twice in each vibration. Young people hear up to about 20 000 vibrations a second, so you need a little over 40 000 samples.

## One question for all three

Text, image, sound: the recipe is the same. **How many things are stored × how many bits for each.**

| | How many? | Bits for each |
| text | characters | 8 or more |
| image | width × height | colour depth |
| sound | rate × seconds × channels | bit depth |

## Test your ears and eyes

Save the same photo with 256, 16 and 2 colours and find the step where it starts to hurt. Where do you see it first: in the sky, in a face or in the letters of a sign? Then explain it with the word *colour depth*. (The sky goes first. It has many blues that lie close together.)
