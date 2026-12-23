## Letters are numbers in disguise

In 1963 people agreed on a table: **ASCII**. Everyone who keeps to it can read everybody else’s texts.

| Character | Dec | Binary |
| space | 32 | 0100000 |
| 0 | 48 | 0110000 |
| A | 65 | 1000001 |
| B | 66 | 1000010 |
| a | 97 | 1100001 |

::: Notice something
? a) How far is it from A to a? b) Which bit changes? c) What code has the *character* 5?
97 − 65 = 32
48 + 5 = 53
= a) 32 b) just one: the one worth 32. c) 53. The character "5" is not the number 5!
:::

::: Decode
? 1000011 1000001 1000010
64 + 3 = 67; 64 + 1 = 65; 64 + 2 = 66
= CAB
:::

```py
for ch in "Hi!":
    print(ch, ord(ch))
print(chr(67) + chr(97) + chr(116))
---
H 72
i 105
! 33
Cat
```

## Seven bits are not enough for the world

7 bits: 128 characters. That is enough for English, but there is no **ŵ** as in Welsh, no **é**, no Chinese, and no £!

**Unicode** has a number for every character of every script, over 150,000 so far, from hieroglyphs to the smiling face. To save space, common ones take one byte, rarer ones up to four.

::: Two sizes
? "Hello" in ASCII with 1 byte per character. How big? And why is a page of Chinese often bigger than one in English with the same number of signs?
= 5 bytes. Chinese signs mostly need 3 bytes each
:::

::: What has gone wrong?
? On a sign outside a shop: "Only Â£5"
= The text was saved in one encoding and read in another. The bits are right, the table is wrong
:::

## Units: a staircase with steps of 1,000

bit → (÷ 8) → byte → (÷ 1,000) → KB → MB → GB → TB → PB

::: Going up and down
? a) 24,000 bits in KB b) 3.5 GB in MB c) 750 MB in GB
24,000 ÷ 8 = 3,000 bytes; 3,000 ÷ 1,000 = 3
= a) 3 KB b) 3,500 MB c) 0.75 GB
:::

**Small b, big B:** *Mb* are mega**bits** (used for the speed of a line), *MB* mega**bytes** (used for the size of a file).

::: A film on the train
? 1.2 GB, at 40 megabits per second
1.2 GB = 1,200 MB; 1,200 × 8 = 9,600 megabits
9,600 ÷ 40 = 240
= 240 seconds, 4 minutes
:::

(In some books 1 KB has 1,024 bytes. In your exams 1,000 is accepted.)

## Lossless: folding, not cutting

**Run-length encoding** counts repeats.

!pixel 11110000 11111100 00000011 | Row by row: 4 dark, 4 white …

::: Compress it
? WWWWWWWWBBBWWWWW
= 8W 3B 5W: 6 characters in place of 16
:::

::: When does it make it worse?
? RGBRGB
= 1R1G1B1R1G1B: twice as long. Good for drawings and logos with large areas, bad for photos
:::

**Dictionary coding** gives a number to things that recur. Take a line of a song that says the same words over and over: you write the word list once, and then only numbers. This is roughly how ZIP works.

## Lossy: what nobody will miss

**JPEG** leaves out tiny differences of colour that our eyes hardly see. **MP3** leaves out quiet notes that are drowned by loud ones. That is gone for good.

::: Lossy or lossless?
? a) holiday photo for a website b) Python program c) a bank’s table of accounts d) streaming music e) an X-ray of a broken arm
= lossy: a, d. lossless: b, c, e (nobody wants to guess whether that is a crack or a smudge)
:::

::: By how much?
? A picture of 36 MB is only 3 MB afterwards. What is the ratio, and how many per cent have been saved?
36 ÷ 3 = 12
33 ÷ 36 is about 0.917
= 12 to 1, about 92% saved
:::

::: A photo of a photo of a photo
? You open a JPEG, save it, open it again, save it again … 50 times.
= Each time a little is lost, until it is all blotches. Keep the original!
:::

## In one sentence each

- Character set: a **table** that gives every sign a number.
- Lossless: you get back **exactly** what you put in.
- Lossy: you get back something that is **good enough**.
