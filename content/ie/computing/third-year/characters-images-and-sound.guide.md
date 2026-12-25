## Three sums that look alike

Everything in a file is bits, and there are only three recipes for counting them.

| File | Bits |
| text | characters × bits per character |
| image | width × height × colour depth |
| sound | sample rate × bits per sample × seconds |

Each is just *how many pieces* times *how many bits for one piece*. If you forget a formula, ask those two questions.

The answer is in **bits**. For bytes divide by 8, for kilobytes by 1,000 again. Read the question to the last word before you start, because the unit is where marks go missing.

## Text

ASCII uses 7 bits, and in practice a whole byte. It has 128 characters, among them no á, é, í, ó or ú. Unicode has room for more than a million. The price: more bits.

::: The same line twice
? “Dia duit!” in 8-bit and in 16-bit characters
3 letters, 1 space, 4 letters, 1 mark: 9 characters
9 × 8 = 72 bits
9 × 16 = 144 bits
= 9 bytes or 18 bytes
:::

A practical trick with codes: a capital and its small letter differ by exactly 32. G is 71, so g is 103.

## Images

An old page is laid under a scanner. The software asks two things: how many dots, and how many colours?

**How many dots** is the resolution, width × height. **How many colours** decides the colour depth. With *n* bits you have 2 to the power *n* different patterns, one for each colour.

| Bits | 1 | 2 | 3 | 4 | 8 | 24 |
| Colours | 2 | 4 | 8 | 16 | 256 | about 16.8 million |

Now the other direction, which is asked more often. *A drawing uses 20 colours. How many bits?* Four bits give 16, which is not enough. Five give 32. So it takes 5, and 12 patterns stay unused. Always round **up**.

::: A scan
? 300 × 200 pixels in 16 colours. How many kilobytes?
16 colours need 4 bits
300 × 200 = 60,000 pixels
60,000 × 4 = 240,000 bits
240,000 ÷ 8 = 30,000 bytes
= 30 kB, plus a little for the metadata
:::

The usual mistake is 60,000 × **16**. Sixteen is the number of colours, not the number of bits.

**Metadata** is data *about* the picture: its size, the date, the camera, often the place. That last one is worth knowing before you put a photo of your house on the internet.

What happens if you double both sides of the picture? Not twice but **four times** as many pixels.

## Sound

A microphone turns the air into a voltage that rises and falls. The computer measures it again and again. Each measurement is a **sample**. How often it measures is the *sample rate*, in hertz. How finely it can note the height is the *sample resolution*, in bits.

::: A short recording
? 4 seconds at 20,000 Hz with 16 bits
20,000 × 4 = 80,000 samples
80,000 × 16 = 1,280,000 bits
1,280,000 ÷ 8 = 160,000 bytes
= 160 kB in mono, twice that in stereo
:::

A CD uses 44,100 samples a second. Why that many? People hear up to about 20,000 vibrations a second, and you need at least two measurements for every vibration to catch it. A phone call does with far fewer, and that is why music down the phone sounds so thin.

## Better or smaller?

You cannot have both. Every step in quality has to be paid for in bits.

- Speech for a podcast: a low rate is fine.
- A plan or a diagram: few colours are enough.
- A poster that will be looked at from close by: many pixels.

Enlarging a small picture afterwards does not help. The dots that were never scanned are not there. The computer can only guess them.

## Let Python count

```py
def image_kb(width, height, bits):
  return width * height * bits / 8 / 1000

print(image_kb(300, 200, 4))
print(image_kb(600, 400, 4))
---
30.0
120.0
```

There you can see the *four times* again.

## Check yourself

1. How many bits per pixel do 100 colours need?
2. An image is 40 × 50 pixels with 8 bits each. How many bytes?
3. A recording is made at double the sample rate and half the length. What happens to the size?

*Answers: 1. Seven, since 6 bits give only 64. 2. 2,000. 3. It stays the same.*
