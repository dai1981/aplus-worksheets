## Pack a swag

A swag is mattress, sheets and tent in one. Rolled up, it fits on any ute. You roll it out in the evening: everything's there again, not one thread less. That's **lossless**. Dried meat's different: the water's gone, it weighs half, it keeps for weeks. But no one makes a steak out of it again. That's **lossy**.

::: Swag or jerky?
? a) ZIP b) JPEG c) MP3 d) PNG
= a) swag b) jerky c) jerky d) swag
:::

## Why at all?

::: A photo with 4,000 × 3,000 pixels, 24 bits each
12,000,000 × 3 bytes
= 36 MB. As a JPEG perhaps 4 MB
:::

::: Uploading ten of them from a farm with 2 megabits a second
uncompressed: 360 MB = 2,880 megabits → 1,440 s. JPEG: 40 MB = 320 megabits → 160 s
= 24 minutes or not even 3
:::

Less room, less waiting, less data used, less power in the data centres.

## Lossless 1: count instead of repeating

**Run-length encoding.** One line from a picture with sky and a roof:

!pixel BBBBBRRRRRRBBBBB | 5 blue, 6 red, 5 blue.

*5B 6R 5B*: six signs instead of 16.

::: Pack it
? BBBBBBBBBBRBBBB
= 10B 1R 4B
:::

```py
def rle(s):
    out = ""
    n = 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            n += 1
        else:
            out += str(n) + s[i - 1]
            n = 1
    return out

print(rle("BBBBBRRRRRRBBBBB"))
print(rle("BRBRBR"))
---
5B6R5B
1B1R1B1R1B1R
```

::: What does the second line show?
= Twice as long as before! RLE is only good where there's a lot the same side by side: drawings, scans, logos. Not a photo of gum leaves
:::

## Lossless 2: a dictionary

*the possum in the tree and the possum on the roof*. Write down: 1 = the, 2 = possum. Then: *1 2 in 1 tree and 1 2 on 1 roof*. ZIP works in a similar way.

::: Why can't you zip a ZIP again and make it smaller still?
= There's nothing repeated any more. Otherwise you could shrink every film to one byte
:::

## Lossy: what nobody misses

- **JPEG:** your eye's good at bright and dark, but poor at small differences in colour. So these are thrown out.
- **MP3:** a quiet tone right next to a loud one can't be heard. Out with it.
- **Video:** the background hardly changes. Only the **differences** to the picture before are saved.

::: When do you see it?
= With strong compression: little squares in the sky, fringes round letters. And it's worse **every time** you save it as a JPEG
:::

## Decide

::: Lossless or lossy, and why?
? a) source code b) a voice message c) a scan of a contract d) a live stream of the footy e) a photo you still want to work on
= a) lossless: one sign wrong and nothing works b) lossy c) lossless d) lossy: it has to be quick e) lossless (RAW, PNG), only at the end a JPEG
:::

::: Two answers that get no marks
? *"Compression makes it better."* · *"Lossy means that the file's broken."*
= It makes it **smaller**. And a lossy file is complete and opens normally; only certain details have been left out for good
:::

## The packing competition

On squared paper draw a black and white picture with 16 × 16 boxes. Write each line as RLE and count the signs. Compare with 256. Then: who can draw a picture that packs **as badly as possible**? And which nice one packs best? Save a photo at five quality levels as well and ask ten people from which level on they notice something.
