## 200 photos over a slow line

A hut warden has counted plants all summer and photographed each plot: 200 photos of 6 MB each. The line to the valley manages 2 Mb/s.

::: How long?
? Work it out.
= 200 × 6 = 1200 MB = 9600 Mb. 9600 ÷ 2 = 4800 seconds, 80 minutes
? With a tenth of the size?
= 8 minutes
:::

Compression is not a trick for full phones only. It decides what is possible at all on a slow or expensive line.

## Two families

| | Lossless | Lossy |
| idea | say the same thing more shortly | leave out what nobody misses |
| back to the original? | bit for bit | never |
| for | text, code, spreadsheets, diagrams | photos, music, film |
| formats | ZIP, PNG, FLAC | JPEG, MP3, MP4 |

::: Which family for the warden?
? The photos are used to count tiny seedlings, and somebody will zoom in.
= Careful: lossy may smear just what she is counting. Lossy with high quality and a test on one photo, or send the small ones now and carry the originals down on a card
:::

There is not one right answer. In an assessment, you get the marks for the **reason**.

## Run-length encoding, honestly

!pixel 0000111100 0011111111 0111111111 0001111000 | 10 pixels a row

::: Do the sums
? Row 1 in RLE. How many bits, if a run is 4 bits for the number and 1 for the colour? Without RLE it is 10 bits.
= 4W 4B 2W: 3 runs × 5 bits = 15 bits. **Worse** than 10!
? A row with 100 pixels, 60 white and 40 black? (7 bits for the number.)
= 2 × 8 = 16 bits instead of 100. Long runs make it worthwhile
:::

```py
def rle(text):
    out = ""
    i = 0
    while i < len(text):
        n = 1
        while i + n < len(text) and text[i + n] == text[i]:
            n = n + 1
        out = out + str(n) + text[i]
        i = i + n
    return out

print(rle("WWWWBBBBWW"))
print(rle("KIWI"))
---
4W4B2W
1K1I1W1I
```

## Short codes for common things

In Morse code, E is one dot and Q is long. Compression does the same: letters that come often get few bits.

::: Count it
? In *AROHANUIARO* use A = 0, R = 10, O = 110, and 5 bits for each other letter with 111 in front. How many bits for *ARO* instead of 3 × 8?
= 1 + 2 + 3 = 6 instead of 24
? Why may no code be the beginning of another one?
= Otherwise nobody knows where a letter ends. With 0, 10 and 110 it is always clear
:::

## How JPEG gets so small

Your eye sees small differences in **brightness** well, and small differences in **colour** badly. So JPEG stores colour more coarsely and smooths out tiny detail, block by block. At very low quality you can see the blocks, and little ghosts beside sharp edges. That is why a screenshot with text should be a PNG.

MP3 does it with sound: a quiet tone right beside a loud one is not heard, so it is left out.

## Compression ratio

::: Compare
? From 48 MB to 6 MB, and from 900 kB to 300 kB. Which one was squeezed more?
= 48 ÷ 6 = 8 to 1. 900 ÷ 300 = 3 to 1. The first
? An MP3 is squeezed again with ZIP. What do you expect?
= Hardly anything. The repeats are already gone
:::

## At home

Look at the settings of a messaging app: does it send photos in full quality? Send the same picture through the app and as a file, and compare both on a big screen. Which one would you give to the printer for Nana's birthday?

## Try it yourself

1. Undo *3K1E2A5*. What is the trouble with digits in the text? How would you solve it?
2. Make a file that RLE makes ten times smaller, and one that it makes twice as big.
3. Explain to a grown-up in three sentences why not every file can be made smaller.
