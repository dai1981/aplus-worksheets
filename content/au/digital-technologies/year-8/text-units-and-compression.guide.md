## Telegram through the desert

In 1872 the Overland Telegraph was finished: 3,200 km of wire from Port Augusta to Darwin. For every letter there were agreed clicks. The machine didn't know any letters; the people at both ends had the same **table**. That's just how it is today, only the table's called **ASCII** or **Unicode**, and the clicks are bits.

| Sign | Code | Sign | Code |
| A | 65 | a | 97 |
| B | 66 | b | 98 |
| Z | 90 | z | 122 |
| 0 | 48 | space | 32 |

::: Work it out
? What's a) the code for G b) the letter for 77 c) the code for *g*?
A = 65, 6 further. 77 − 65 = 12 further. 97 + 6
= a) 71 b) M c) 103
:::

::: Why is "Zebra" before "apple" when a computer sorts?
= Z is 90, a is 97. All capitals come before all small letters
:::

## 128 signs, and then?

ASCII has 7 bits: 128 signs, made for English. No *é*, no *你好*, no emoji, and also not the letter *ŋ*, which many First Nations languages in Australia need. **Unicode** has room for more than a million signs, and well over 100,000 of them have been given out.

## From bit to terabyte

| Unit | How much | For example |
| byte | 8 bits | one letter |
| kilobyte (kB) | 1,000 bytes | a short email |
| megabyte (MB) | 1,000 kB | a minute of music |
| gigabyte (GB) | 1,000 MB | a film in low quality |
| terabyte (TB) | 1,000 GB | a laptop's big SSD |

(Sometimes people count with 1,024. In a task it'll say which one's meant.)

::: How many photos of 4 MB fit on a 64 GB card?
64 GB = 64,000 MB. 64,000 ÷ 4
= 16,000
:::

::: The trap in the ad: *NBN 100 megabits per second*
? How long does 1 GB take?
100 megabits are 12.5 mega**bytes** a second. 1,000 ÷ 12.5
= 80 seconds, not 10. Small **b** is bits, big **B** is bytes
:::

## Say it shorter

**Lossless:** you get every bit back. **Lossy:** something's gone for good, but hopefully nobody notices.

**Run-length encoding:** *WWWWWWBBBWW* → *6W 3B 2W*.

::: Pack and unpack
? a) AAAAAAAACC b) 4X1Y4X
= a) 8A 2C b) XXXXYXXXX
:::

::: When does it get longer?
? ABCABC
= 1A1B1C1A1B1C: 12 signs instead of 6. Without repetitions there's nothing to pack
:::

## Which method for what?

::: Lossless or lossy?
? a) your school essay b) a holiday photo for a chat c) a program d) music on the bus e) an X-ray
= a) lossless b) lossy c) lossless: one wrong bit and it crashes d) lossy e) lossless
:::

And if you save a JPEG over and over again? Every time a bit more is lost. Like a photocopy of a photocopy.

## Be a telegraph station

Send a message with 10 words as ASCII numbers. Count: how many bits is it (8 per sign, spaces count too)? Now think up your own **shorter** table for this message: the most frequent letters get the shortest codes. How many bits do you save? And where does it go wrong if one code is the beginning of another?
