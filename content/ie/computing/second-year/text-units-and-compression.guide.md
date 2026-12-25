## How do you send the letter é?

Early computers in America had codes for 128 characters: the letters A to Z, large and small, the digits, some signs. That was **ASCII**, and it was enough for English. It was not enough for *Seán*, *Gráinne* or *fáilte*. In many old Irish databases the fadas are simply missing, and people got letters with their name spelt wrongly.

**Unicode** ended this. It has a number for every sign that people write anywhere, from é to 漢 to ☘ and the emojis. The first 128 numbers are the same as in ASCII, so old files still work.

| Character | A | a | 0 | é | ☘ |
| Number | 65 | 97 | 48 | 233 | 9752 |

Look at the 0. The *character* zero has the number 48. It is a mark, not the quantity nothing.

The letters stand in order, so you can count. From A to F there are 5 steps: 65 + 5 = 70. A small letter is always 32 more than the capital: f is 102.

## How big is a text?

> number of characters × bits for each character

Spaces and full stops count too. In the questions here a Unicode character takes 16 bits, which is 2 bytes.

::: A text message
? “See you at 7!” in 16-bit Unicode: how many bits, how many bytes?
See (3), space, you (3), space, at (2), space, 7!  (2)
that makes 13 characters
13 × 16 = 208 bits
208 ÷ 8 = 26
= 208 bits, or 26 bytes
:::

In real life most web pages use UTF-8, a clever form of Unicode that needs only 1 byte for a plain English letter and more for rarer signs.

## A ladder of units

| Unit | is | Roughly |
| bit | one 0 or 1 | the answer to a yes-or-no question |
| byte | 8 bits | one letter |
| kilobyte | 1,000 bytes | half a page of text |
| megabyte | 1,000 kB | a minute of music |
| gigabyte | 1,000 MB | an hour of video or a bit less |
| terabyte | 1,000 GB | the disk in a good laptop |

One step up: divide by 1,000. One step down: multiply. Only between bit and byte the number is 8. You will also see 1,024 used. It is 2 to the power of 10, and memory chips are built that way. The questions on this page tell you to use 1,000.

Watch the small letter as well: **b** is for bits, **B** is for bytes. A line with 80 Mb per second carries 10 MB in that time.

## Making it smaller

**Run-length encoding** counts repeats. *AAAAABBBC* becomes 5A 3B 1C.

In long runs it is brilliant, in a mixture it is useless. *ABAB* turns into 1A 1B 1A 1B, which is **longer** than before. So it suits drawings with large flat areas and not photographs.

Be careful with rows of 0 and 1. “40 61” does not mean forty and sixty-one. It means *four zeros, six ones*.

| | Lossless | Lossy |
| After unpacking | exactly the original | nearly the original |
| How it saves | writes repeats more briefly | leaves out what you hardly notice |
| Examples | zip, PNG | JPEG, MP3, video |
| Never use it for | | texts, programs, bank data |

Why not for texts? Because a letter that is “nearly right” is wrong. In a photo of a beach nobody misses one grain of sand.

And lossy happens again **each time**. Open a JPEG, change it, save it as a JPEG: a little more is gone. Keep the first version.

## Try this

Write a line of 20 letters with only A and B so that run-length encoding makes it as short as possible. Then write one that makes it as long as possible. What is the difference? With one letter you get 20A. With ABAB… you get twenty pairs.

## Check yourself

1. A is 65. What is the code of the letter H?
2. How many bytes does a text of 90 characters take in 16-bit Unicode?
3. Encode 1110000011.

*Answers: 1. 72. 2. 180. 3. 31 50 21: three ones, five zeros, two ones.*
