## An idea from the days of wireless

In 1907 Marconi opened a station on the bog near Clifden and sent messages through the air to Canada, in Morse code. Somebody had thought well about that code. The letter E, the commonest in English, is a single dot. Q, which hardly ever turns up, is dash dash dot dash. **Short signs for what comes often, long ones for what is rare.** The message gets shorter and not one letter is lost.

This is still one of the two great ideas behind *zip* and *PNG*. The other one is even simpler: **do not say the same thing twice.**

## Idea one: count the repeats

In **run-length encoding** you write how many, then what.

::: Encode a row
? BBBBBBYYBBBBGGGGGGGG
six B, two Y, four B, eight G
= 6B 2Y 4B 8G: 8 characters where there were 20
:::

With a black and white picture the data is 0 and 1, and that needs a cool head. *50 31* reads: five zeros, three ones. Take the numbers in pairs, and at the end add up the counts. They must give the length of the row. That check finds nearly every error.

And when it goes wrong: *RGBRGB* becomes 1R 1G 1B 1R 1G 1B, twice as long. A photo of heather, where no pixel is the same as its neighbour, is hopeless for this method.

## Idea two: a little dictionary

Give each word that comes back a number, and write the number from then on. “the more the merrier the more the better” needs only four entries: the, more, merrier, better. Eight words are then eight small numbers.

## The other road: throw something away

Some files are for eyes and ears, and these can be fooled.

- **JPEG** knows that we see brightness finely and colour only roughly. It keeps the first and is careless with the second.
- **MP3** knows that a loud drum covers a quiet whistle in the same moment. What nobody would hear is left out.

This is **lossy** compression. The files become ten times smaller, and there is no way back.

| Ask yourself | Then |
| Must every bit be right? A program, a text, a table of numbers | lossless |
| Will I go on editing it? | lossless while you work |
| Is it only to be looked at or listened to, and does it have to load quickly? | lossy |
| Is it a drawing with few colours and sharp edges? | PNG: a JPEG makes grey dirt around the letters |

*Lossy* does not mean *bad*. Without it there would be no video calls. One minute of raw HD video takes about 9 gigabytes. No phone network could carry that.

## Sums with files

::: How many songs?
? A song has 30 MB uncompressed. MP3 needs a tenth. How many fit into 6 GB?
30 ÷ 10 = 3 MB for one song
6 GB = 6,000 MB
6,000 ÷ 3 = 2,000
= 2,000 songs, instead of 200
:::

The **compression ratio** compares the two sizes. From 30 to 3 is 10 : 1.

Less to store also means less to send. At 24 megabits a second (that is 3 megabytes) the raw song takes 10 seconds and the MP3 one second. Multiply by millions of listeners and you see why it saves money and electricity too.

## Pack and unpack

```py
def pack(text):
  out = ""
  count = 1
  for i in range(1, len(text) + 1):
    if i < len(text) and text[i] == text[i - 1]:
      count = count + 1
    else:
      out = out + str(count) + text[i - 1]
      count = 1
  return out

print(pack("BBBBBBYYBBBB"))
print(pack("RGBRGB"))
---
6B2Y4B
1R1G1B1R1G1B
```

Try to write `unpack`. If unpacking gives you back the text you began with, for *every* text you try, then your method is lossless. That is the definition, turned into a test.

## Two mistaken beliefs

*“Zip it twice, and it gets smaller still.”* No. After the first time there are no repeats left to find.

*“A compressed file must be damaged.”* No. A zip file gives back exactly what you put in.

## Check yourself

1. Encode 0000000110.
2. Decode 3A 1B 2A.
3. You scan a signed contract, and you put a holiday clip on a web page. Which kind of compression for each?

*Answers: 1. 70 21 10. 2. AAABAA. 3. Lossless for the contract, lossy for the clip.*
