## One bit pattern, three meanings

01000001. What is that? As a number 65. As a character "A." As a pixel a dark gray. As a sound sample a small height of a wave. **The bits do not know what they mean.** Only the program that reads them decides. If you open a picture in a text editor, you see nonsense, because the editor takes the pixels for letters.

## Characters: from ASCII to emoji

| Character set | Bits | Characters |
| ASCII | 7 | 128 |
| extended ASCII | 8 | 256 |
| Unicode (UTF-16) | 16 or 32 | more than a million possible |
| Unicode (UTF-8) | 8 to 32 | the same ones, but short for English |

::: Size of a text
? 52 characters (a) in 8-bit ASCII (b) in a 16-bit Unicode encoding. How many bits?
52 × 8 and 52 × 16
= 416 and 832 bits. Spaces and punctuation marks count as well!
:::

**Why did people not take Unicode at once?** In 1963 memory was terribly expensive, and hardly anybody thought of Chinese or emojis. A decision that was good at that time became a problem later. (Do you know the garbled "CafÃ©" instead of "Café"? There UTF-8 was read as an old 8-bit set.)

```py
for t in ["Cafe", "Café", "😀"]:
    print(t, len(t), len(t.encode("utf-8")))
---
Cafe 4 4
Café 4 5
😀 1 4
```

Characters and bytes are not the same!

## Images: three numbers

**bits = width × height × color depth**

::: With 256 colors
? 100 × 50 pixels, 256 colors. How many bytes?
256 = 2^8, so 8 bits
100 × 50 × 8 = 40,000 bits
40,000 ÷ 8 = 5,000
= 5,000 bytes. (With 8 bits a pixel is exactly 1 byte. So the short way was 100 × 50.)
:::

::: Calculate backward
? A picture has 60,000 bytes and 200 × 100 pixels. How many colors can it have?
60,000 × 8 = 480,000 bits
480,000 ÷ 20,000 = 24 bits per pixel
= 2^24, about 16.7 million
:::

### Resolution is two things

"4,000 × 3,000 pixels" says how many there are. "300 ppi" says how close together they are printed. The same photo looks razor-sharp on a postcard and coarse on a poster at the bus stop. (But nobody looks at that from 10 inches away.)

::: How large can I print it?
? 3,000 pixels wide, at 300 pixels per inch
3,000 ÷ 300
= 10 inches
:::

### Metadata: what is not in the picture

In a photo file there is also the date, camera, exposure – and often the **place** where it was taken. If you post a photo of your cat, you may be posting your address. Many networks remove it, but not all.

## Sound: how often, how fine, how long

**bits = sample rate × bit depth × seconds** (× 2 for stereo)

::: In bytes
? 8,000 Hz, 24 bits, 8 seconds
8,000 × 24 × 8 = 1,536,000 bits
1,536,000 ÷ 8
= 192,000 bytes
:::

::: One minute of CD music
? 44,100 Hz, 16 bits, stereo, 60 seconds
44,100 × 16 × 60 × 2 = 84,672,000 bits
84,672,000 ÷ 8 = 10,584,000 bytes
= about 10.6 MB. As an MP3 it is only about 1 MB. How that is done, you will see in the unit on compression.
:::

### What do you hear when a value is too small?

| Too low … | Sounds … |
| sample rate | dull: high tones are missing, or wrong low tones appear |
| bit depth | noisy, like through a layer of sand |

The "wrong tones" are called *aliasing*. You know it from movies: the wheels of a coach seem to turn backward, because the camera takes too few pictures per second.

::: How high?
? A phone line samples 8,000 times per second. Up to which tone is that enough?
At least two samples are needed for each wave.
= up to 4,000 Hz. This is enough for speech. Music on hold always sounds awful, and now you know why.
:::

## Bit rate: how much per second?

Bit rate = file size ÷ time. An MP3 with 256 kb/s needs 256,000 bits each second. If your connection is slower than that, the music stutters.

::: Will the video run?
? 1,920 × 1,080 pixels, 24 bits, 30 pictures per second, uncompressed
1,920 × 1,080 × 24 × 30 = 1,492,992,000 bits per second
= about 1.5 **giga**bits per second. No home network can do that. Without compression there would be no streaming.
:::

## Three questions before each calculation

1. **How many** things? (characters, pixels, samples)
2. **How many bits** for each?
3. In which **unit** is the answer wanted?

Write the unit behind every single line. Then you see at once whether the ÷ 8 is still missing.

**Your turn as an engineer:** a voice recorder has 512 MB. People should be able to record at least 20 hours of speech in mono. Choose a sample rate and a bit depth, and prove that it fits. *(For example 8,000 Hz and 8 bits: 8,000 bytes × 72,000 s = 576 MB: too much! What could you do?)*
