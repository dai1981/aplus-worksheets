## Why do we do it at all?

::: Without compression
? A film with 25 pictures a second, 1920 × 1080 pixels, 24 bits. One second is about 156 MB. How long would the film be that fits on a phone with 128 GB?
128,000 ÷ 156 is about 820 seconds
= Under 14 minutes. Streaming, video calls and photos in a chat exist only because of compression
:::

Name the reasons in the exam like this:

1. it takes up **less storage**
2. it is sent **faster** (fewer bits, fewer packets)
3. it uses up **less of a data allowance**

"It makes it faster" on its own isn’t enough. *What* does?

## The question to ask

**Would anybody notice if a little were missing?**

- *Yes, it would be ruined* → **lossless**: program, text, spreadsheet, medical scan
- *No* → **lossy**: photo, music, film for watching

::: One is a trap
? A photographer wants to *edit* her pictures for a book. Lossy or lossless?
= Lossless (or RAW), although they are photos. She will save them many times, and print them large. It depends not on the type of file, but on the **purpose**
:::

## Lossless: Huffman, a little further

In 1951 a student in America, David Huffman, was allowed to choose: write the exam, or a paper on the best possible code. He almost gave up. Then he had his idea: **frequent signs get short codes, rare ones long ones.** Morse already had E as a single dot.

Text: **BANANAS** (A 3 times, N twice, B and S once)

!tree root(A,x(N,y(B,S))) | Left is 0, right is 1

| Sign | Code |
| A | 0 |
| N | 10 |
| B | 110 |
| S | 111 |

::: Encode, and count
110 0 10 0 10 0 111
3 + 1 + 2 + 1 + 2 + 1 + 3 = 13
7 × 7 = 49
= 13 bits instead of 49 in 7-bit ASCII
:::

::: Decode
? 0 1 0 1 1 0 0
0 → A, 10 → N, 110 → B, 0 → A
= ANBA. No commas are needed, for no code is the beginning of another
:::

(Not every exam board asks for this. Look it up in your specification. The *idea*, though, helps with all.)

## Run-length: when it’s good, when it isn’t

::: A row of a scanned form
? 60 white, 2 black, 38 white. With 1 byte for each number and 1 for each colour.
100 pixels at 1 byte: 100 bytes
3 runs × 2 bytes = 6 bytes
= 6 in place of 100
:::

::: A row of a photo of a lawn
? 100 pixels, each a slightly different green.
100 runs × 2 = 200 bytes
= Twice as much. RLE needs **long runs of the same value**
:::

## Lossy: how the ear is outwitted

- Notes too high for most people: out.
- A quiet flute right beside a loud drum: you don’t hear it, so out.
- In pictures: small changes of *colour* are thrown out sooner than changes of *brightness*, since our eyes are poor at the former.

::: Test your ears
? The same song at 320 and at 64 kilobits per second. What do you listen for?
= Cymbals, applause, the breath of the singer. They get watery first
:::

::: How big is the song?
? 4 minutes at 128 kilobits per second
4 × 60 = 240 seconds
240 × 128 = 30,720 kilobits
30,720 ÷ 8 = 3,840 KB
= about 3.8 MB. As a CD track it would be some 42 MB
:::

## Four statements: true or false?

::: Decide
? a) After lossy compression you can get the original back with the right program. b) Lossless files are always smaller than lossy ones. c) A ZIP of a JPEG is hardly smaller. d) Quality gets worse with lossless.
= a) false: gone is gone b) false, usually the other way round c) true: the repeats are already out d) false
:::

## A model answer (4 marks)

> *A school puts pupils’ music recordings on its website. Justify which type of compression it should use.*

::: One possible answer
= Lossy. The files become much smaller than with lossless, **so** they take up less room on the server and visitors can listen without waiting long. Some detail is lost for good, **but** most listeners will not notice it, **as** mainly sounds are removed that we hardly hear. The school should keep the originals, in case it needs them again
:::
