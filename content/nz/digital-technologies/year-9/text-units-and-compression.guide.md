## One letter, one number

When you press K, no K goes into the computer. A number does: 75. The table that both sides agree on is called **ASCII**.

| Character | A | B | Z | a | b | 0 | 9 | space |
| Code | 65 | 66 | 90 | 97 | 98 | 48 | 57 | 32 |

::: Work it out, do not look it up
? What are the codes for H and for h?
= H is 7 steps after A: 72. Small letters are always 32 more: 104
? What does the computer store for the **character** 7?
= 48 + 7 = 55, and not 7
:::

This is why "Zoe" comes before "adam" when a simple program sorts: 90 is less than 97.

## 128 were not enough

ASCII has 128 characters, made for American typewriters. No ā, no ş, no 水. **Unicode** gives a number to every character of every writing, more than 140 000 by now. In the usual form, UTF-8, the old ones keep one byte and others need two to four.

```py
print(len("Māori"), len("Māori".encode("utf-8")))
print(ord("ā"), ord("a"))
---
5 6
257 97
```

::: One more byte
? A message has 160 characters, 9 of them with macrons. How many bytes in UTF-8?
= 151 × 1 + 9 × 2 = 169 bytes
:::

## Bits, bytes and the rest

| Unit | Bytes | For example |
| byte | 1 | one letter |
| kilobyte | 1000 | half a page |
| megabyte | a million | a minute of music |
| gigabyte | a thousand million | an hour of film |
| terabyte | a million million | a big disk |

(You will also meet 1024 instead of 1000. The question says which one is meant.)

::: The b and the B
? Your internet does 100 Mb/s. How long does a film of 5 GB take?
= Small b means **bits**. 100 megabits are 12.5 megabytes a second. 5000 ÷ 12.5 = 400 seconds, not quite 7 minutes
? What did somebody do who got 50 seconds?
= Took bits for bytes and was wrong by a factor of 8
:::

## Lossless: saying it more shortly

**Run-length encoding** counts instead of repeating.

!pixel 00000111 01111111 11111111 00111000 | Row 1: 5 white, 3 black

::: Encode and decode
? *WWWWWBBBWWWWWWWW* / *3A 1B 6C*
= 5W 3B 8W. AAABCCCCCC
? And *ABABAB*?
= 1A 1B 1A 1B 1A 1B. It is **twice as long** as before! RLE is good for drawings and bad for text
:::

Another way is a small dictionary: write *whenua* once, and after that only "number 1".

## Lossy: leaving something out

| | Lossless | Lossy |
| everything comes back? | exactly | no, but nearly |
| how small | about half | a tenth and less |
| examples | ZIP, PNG, FLAC | JPEG, MP3, most video |

::: What would you take?
? *A program. The scan of a Treaty document for an archive. Holiday photos. A bank list.*
= Lossless: one wrong bit and it does not run. Lossless: somebody may want to see every scratch in a hundred years. Lossy. Lossless
? You open a JPEG, change something, and save it, twenty times. What happens?
= Each time a bit more is lost. Work on the original and make a JPEG only at the end
:::

## Can everything get smaller?

::: Think it through
? Somebody sells a program that makes **every** file smaller. You run it over its own result again and again. What would come out?
= In the end one single bit. And from it all of the films in the world? It cannot be. What is already squeezed does not get smaller
:::

## At home

Your phone says that the storage is full. Look at what takes up the space. (It is nearly always video.) What can be made smaller, what can go, and what has only this one copy in the world? That last thing must not be deleted before it is somewhere else, too.

## Try it yourself

Take a verse of a waiata or a song you know well and shorten it with a dictionary: each word or line that comes back gets a number. Count the characters before and after. (Your dictionary counts too!)
