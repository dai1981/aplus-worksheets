## Every letter has a number

Computers store only numbers. So people had to agree: which number is an A? In the 1960s the answer was **ASCII**.

| Character | Number | Binary (7 bits) |
| space | 32 | 0100000 |
| 0 | 48 | 0110000 |
| 9 | 57 | 0111001 |
| A | 65 | 1000001 |
| Z | 90 | 1011010 |
| a | 97 | 1100001 |
| z | 122 | 1111010 |

You need to know only **A = 65** and **a = 97**. The rest is counting.<!--wrong-->

::: Count on
? Which number has F? And which letter is 104?
A 65, B 66, C 67, D 68, E 69, F 70. And 104 − 97 = 7 places after a.
= 70, and h
:::

Did you notice? Small letters are always 32 more than capitals. So only *one bit* changes.

```py
print(ord("A"), chr(104))
word = "Hi!"
for ch in word:
    n = ord(ch)
    print(ch, n, format(n, "08b"))
---
65 h
H 72 01001000
i 105 01101001
! 33 00100001
```

**The digit "7" is not the number 7.** As a character it is 55. That is why you must turn an input into an int.

## 128 characters are not enough

7 bits give 2^7 = 128 characters: fine for English. But é, ñ, Greek, Arabic, 漢字, and emojis? **Unicode** has room for more than a million characters. In the usual form (UTF-8) an English letter takes 1 byte, an é takes 2, and an emoji 4.

::: How large is the text?
? A novel has 500,000 characters, 1 byte each. How many kB, and how many MB?
500,000 ÷ 1,000 = 500 kB. 500 ÷ 1,000 = 0.5 MB.
= 500 kB or 0.5 MB. One photo is ten times as large as the whole book!
:::

## The ladder of units

!flow bit ; byte: 8 bits ; kB: 1,000 bytes ; MB: 1,000 kB | And then on: GB, TB, always × 1,000.

Going *up* the ladder to a larger unit you **divide**; going *down* you **multiply**.

| | about |
| 1 byte | a letter |
| 1 kB | half a page of text |
| 1 MB | a minute of music |
| 1 GB | a quarter of an hour of HD video, or more |
| 1 TB | 250,000 photos |

::: How many fit?
? A stick has 32 GB. A photo has 4 MB. How many photos?
32 GB = 32,000 MB
32,000 ÷ 4 = 8,000
= 8,000 photos
:::

(In some books 1 kilobyte has 1,024 bytes, because 2^10 = 1,024. The exact name for that is *kibibyte*, KiB.)

## Compression: say it shorter

### Run-length encoding (RLE)

Do not write all, but count: *how many of what*.

!cells W W W W W B B W W W noidx | Ten squares become 5W 2B 3W.

::: Pack and unpack
? (a) Pack AAAABBBCCCCCCD (b) Unpack 3X1Y4Z
= (a) 4A3B6C1D: 8 characters instead of 14 (b) XXXYZZZZ
:::

::: When does it fail?
? Pack ABCDEF with RLE.
1A1B1C1D1E1F has 12 characters instead of 6.
= It gets *longer*. RLE helps only if the same thing comes many times in a row: simple drawings, yes; text and photos, no.
:::

### Dictionary

In "the cat and the dog and the bird" *the* and *and* come again and again. Write them once in a list and use a short code: ZIP files work in this way.

## Lossless or lossy?

- **Lossless:** you get back *every single bit*. RLE, ZIP, PNG.
- **Lossy:** some of it is thrown away forever, namely what people hardly notice. JPEG, MP3, MP4. The file gets *much* smaller.

::: What may lose something?
? (a) a vacation photo for a chat (b) a Python program (c) your essay (d) music for the bus
One wrong character, and a program does not run any more.
= (a) and (d) lossy; (b) and (c) only lossless
:::

**Never do this:** open a JPEG, change something, save it, again and again. Each time a bit more is lost. Keep the original!

::: How much is saved?
? A file shrinks from 24 MB to 6 MB. How much percent is saved?
18 of 24 MB are gone: {18/24} = {3/4}
= 75%
:::

## Test yourself

1. Which text is 72 105? *(Hi)*
2. A song of 40 MB becomes a 4 MB MP3. Can you get the 40 MB back? *(The size, yes. The lost sounds, no.)*
3. Draw a picture with 8 rows of 8 squares. Pack each row with RLE. Did it get shorter? Which picture would be the best, and which the worst? *(One color is best; a chessboard is worst.)*
