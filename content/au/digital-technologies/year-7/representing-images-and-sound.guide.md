## Dots

Stand very close to a dot painting, and you see single points of colour. Step back, and there's a waterhole, a track, a story. For a computer picture it's similar: small coloured squares, **pixels**, and only from a distance is it a face. (The painting has more: its story belongs to someone, and isn't told by the dots alone.)

!pixel 00111100 01000010 10100101 10000001 10100101 10011001 01000010 00111100 | 8 × 8 pixels, 1 bit each: 0 is white, 1 is black.

::: How many bits?
8 × 8 × 1
= 64 bits, that's 8 bytes
:::

## More colours, more bits

With **1** bit per pixel you've got 2 colours. Each further bit doubles it.

| Bits | Colours |
| 1 | 2 |
| 2 | 4 |
| 4 | 16 |
| 8 | 256 |
| 24 | about 16.8 million |

::: You need 10 colours. How many bits?
? 3 bits: 8 colours. Not enough.
= 4 bits. (6 colours are left over)
:::

## How big will the file be?

**width × height × colour depth** = bits. Divided by 8 = bytes.

::: A photo of a quokka
? 2000 × 1500 pixels, 24 bits
2000 × 1500 = 3,000,000 pixels. × 24 = 72,000,000 bits. ÷ 8
= 9,000,000 bytes = 9 MB. (As a JPEG it'll be about 1 MB: compressed.)
:::

::: Twice as wide **and** twice as high?
= Four times the size, not twice
:::

And with a small picture that's been enlarged? No new pixels come. Each one is only drawn bigger: it gets **blocky**. No program can bring back what was never photographed, it can only guess.

## Sound: measuring the wave

A magpie sings. The air trembles. A microphone turns this into a wave, and the computer measures its height again and again, thousands of times a second. Each measurement is a **sample**.

!fn 0 12 -10 10 2 5 9*sin(x) .,0,0.0 .,1,7.6 .,2,8.2 .,3,1.3 .,4,-6.8 .,5,-8.6 .,6,-2.5 .,7,5.9 .,8,8.9 .,9,3.7 .,10,-4.9 .,11,-9.0 .,12,-4.8 | The computer only knows the points. What's between them it doesn't.

- **sample rate:** how **often** per second (CD: 44,100)
- **resolution:** how **precisely**, in bits (CD: 16)

::: What if you only measured every fourth point?
= The high notes would be gone: it'd sound dull, like through a wall. But the file would be a quarter of the size
:::

**samples per second × bits × seconds** = bits.

::: 10 seconds of magpie
? 44,100 per second, 16 bits, one channel
44,100 × 16 × 10 = 7,056,000 bits. ÷ 8
= 882,000 bytes, about 0.9 MB. In stereo twice as much
:::

## Three traps

1. *16 colours* isn't *16 bits* but **4** bits.
2. The answer's asked for in bytes, and you've stopped at bits.
3. *3 minutes* have to become 180 **seconds** first.

::: Which trap?
? 100 × 100 pixels, 256 colours: *100 × 100 × 256*
= The first. 256 colours are 8 bits: 80,000 bits = 10,000 bytes
:::

## Dictate a picture

Draw a picture on 8 × 8 squares with 4 colours (00, 01, 10, 11). Dictate it to someone as pure noughts and ones. How many bits did you have to say? How long did it take? At that speed, how many **days** would the quokka photo last? (One bit a second: 72 million seconds. Divide!)
