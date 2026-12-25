## A postcard and a locked box

Anybody who handles a postcard can read it. If you want to say something only your friend should know, you can hide the card, and hope. Or you can write it so that it makes no sense without a secret. The second way is **encryption**, and it works even when the card is stolen.

Four words, always the same four:

| Word | Meaning |
| plain text | the message that everybody could read |
| cipher text | what it looks like afterwards |
| key | the secret that turns one into the other |
| decrypt | go back with the key |

## Two thousand years old

Julius Caesar wrote to his generals with every letter moved along the alphabet by three places. To use it, count forward, and after Z begin again at A.

!cells noidx plain: A B C D E F G H / cipher: E* F* G* H* I* J* K* L* | A shift of 4: under each letter is the one you write.

::: Encrypt CORK with a shift of 4
? What do you write?
C: count D, E, F, G. Write G.
O becomes S.
R becomes V.
K becomes O.
= GSVO
:::

To **decrypt**, go the other way: 4 back. If a word comes out as nonsense, the first thing to check is the direction. And watch the end of the alphabet: Y with a shift of 4 goes Z, A, B, C.

## Why Caesar would lose today

There are only 25 shifts. Write the cipher text on top of a page and all 25 versions below, and one of them is a word. This is a **brute-force attack**: no cleverness, only patience.

There is a quicker way as well. In English the letter E is the commonest. If the commonest letter in a long secret message is K, then E has probably become K, and the shift is 6. Counting letters like this breaks every cipher that always swaps a letter for the same other letter.

So a good cipher needs two things: **an enormous number of keys**, and **no pattern** left in the result.

## What your phone does

When the address of a page begins with **https**, your browser and the server first agree on a key, in a clever way that lets nobody else learn it. Then everything is scrambled: what you type, what you read, your password. The key usually has 128 bits or more. With every extra bit the number of possible keys doubles.

| Bits in the key | Possible keys |
| 1 | 2 |
| 8 | 256 |
| 16 | 65,536 |
| 32 | about 4 billion |
| 128 | a number with 39 digits |

To try them all would take the fastest computers far longer than the universe has existed.

Many chat apps go one step further. With *end-to-end encryption* only the two phones have the key. The company in the middle carries the message and cannot read it.

## What encryption does not do

- It does not stop a thief from **taking** a laptop or copying a file. It stops him from **reading** it.
- It does not tell you whether the page is honest. A false shop can have https too. The lock means *nobody is listening in*. It does not mean *you can trust these people*.
- It does not help if you give the key away. That is why attackers ask nicely for your password: it is easier than breaking the cipher.

So the whole set of protections belongs together: a long password that you use only once, a second step such as a code on your phone, updates, and a backup that is not connected to the computer. The last one is the answer to **ransomware**, a nasty turn of the same idea: criminals encrypt *your* files and sell you the key.

## Rules, not only tricks

Encrypting is legal and sensible. For anybody who keeps data about people, protecting it well is a duty under the GDPR. A sports club that stores its members' details on an unprotected USB stick, and loses it, has a problem with the Data Protection Commission as well as with its members.

## Program it

Python can shift a letter with two helpers. `ord` gives the number of a letter, `chr` goes back.

```py
def shift(text, n):
  out = ""
  for c in text:
    out = out + chr((ord(c) - 65 + n) % 26 + 65)
  return out

secret = shift("CORK", 4)
print(secret)
print(shift(secret, -4))
print(shift("XYZ", 4))
---
GSVO
CORK
BCD
```

The `% 26` does the jump from Z to A. Now add a loop that prints all 25 shifts of a secret word, and you have broken Caesar’s cipher.

## A challenge for two

Each of you writes a sentence of about ten words, encrypts it with a secret shift and swaps. No hints. Whoever reads the other’s sentence first explains *how*: by trying, by counting letters, or by guessing a short word such as *the*.

## Check yourself

1. Encrypt SLIGO with a shift of 2.
2. QEXLW was made with a shift of 4. What was the word?
3. A stolen file is encrypted. What does the thief still lack?

*Answers: 1. UNKIQ. 2. MATHS. 3. The key.*
