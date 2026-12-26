## The dabbawala cannot read your letter

A letter travels in a lunch box from a kitchen in Borivali to an office in Churchgate. Six people carry it. If it is written on an open slip, all of them can read it. If it is written in a secret way that only two people know, they carry it just as well and learn nothing.

The internet is such a chain of carriers. Every packet passes through routers that belong to strangers. We cannot choose them. So we make the message useless for them: that is **encryption**.

| Word | Meaning |
| plain text | the message as you write it |
| cipher text | the same message, made unreadable |
| key | the secret that turns one into the other |
| encrypt, decrypt | there and back again |

## An old wheel with 25 keys

Julius Caesar is said to have shifted each letter by three places. With key 3, A becomes D and Z becomes C.

| Plain | A | C | T |
| Shift 2 | C | E | V |
| Shift 5 | F | H | Y |

::: Forwards
? Encrypt DOSA with a shift of 4.
D → H, O → S, S → W.
A → E.
= HSWE
:::

To read a message, go the other way. This is where most mistakes happen: the hand counts forwards out of habit.

::: Backwards, past the A
? The message `EZOB` was made with a shift of 1. What does it say?
E goes back to D, Z to Y, O to N.
B goes back to A.
= DYNA
:::

If you must go back from A, continue with Z. With shift 3, the letter B comes from Y: B, A, Z, Y.

A little arithmetic does the same without counting on fingers. Number the letters from A = 0 to Z = 25, add the key, and take the remainder after dividing by 26.

```py
word = "MYSURU"
key = 7
out = ""
for c in word:
    n = (ord(c) - 65 + key) % 26
    out = out + chr(n + 65)
print(out)
---
TFZBYB
```

Notice the two U in the word. Both have become B. That is the weak spot.

## Breaking it in five minutes

There are only 25 useful keys. Write down all 25 and one line will make sense. This is a **brute-force attack**.

There is an even quicker way. In a long English text E is the most frequent letter. If in the cipher text the H stands everywhere, H is probably E, and the key is 3. Arab scholars described this method more than a thousand years ago.

So a cipher is not strong because it looks wild. It is strong if there are too many keys to try, and if the cipher text shows no patterns.

## What your browser does

Modern encryption has keys of 128 or 256 bits. How many is that?

!flow Caesar: 25 keys ; 56 bits: a number with 17 digits ; 128 bits: a number with 39 digits | Every additional bit doubles the number of keys

If each person on earth had a million computers and each of them tried a million keys in a second, trying all 128-bit keys would still take more than a billion years.

When `https` stands before an address, browser and server agree on such a key at the beginning of the visit. How can two strangers agree on a secret while everybody is listening? With two keys that belong together: one is public and can only lock, the other stays with the server and can open. You may hand open padlocks to the whole world as long as you keep the key at home.

## What encryption does not do

| Danger | Does encryption help? | What helps instead |
| somebody reads your data on the way | yes | |
| a stolen laptop | yes, if the disk is encrypted | |
| a virus on the PC | no | anti-malware, updates |
| you tell somebody your OTP | no | silence |
| files are deleted | no | backup |

Learn this sentence for the examination: *Encryption does not prevent data from being stolen; it prevents it from being understood.*

::: True or false?
? “A site with https cannot be a fraud.”
https encrypts the line between you and the site.
A fraudster can have an encrypted line as well.
= false: you are talking privately, but perhaps to a cheat
:::

Ransomware, by the way, uses the very same mathematics against you. It encrypts your files and sells you the key.

## End to end

In many messenger apps you read “end-to-end encrypted”. This means that the text is locked on your phone and opened only on the phone of your friend. Even the company in the middle sees only cipher text. It does see, however, who wrote to whom and when.

In Class X, encryption belongs to the question of secure transmission in e-commerce and to HTTPS in networking. The calculation of ciphers is not asked for in the board paper, but it shows better than any definition what a key is.

## Post without an envelope

Build a wheel from two discs of cardboard, a large and a small one, with the alphabet on both rims and a pin through the middle. Agree on a key with a friend. Then write a message, but let three classmates carry it and try to break it. Now make it harder for them: change the key with every letter, after a word that only the two of you know. How long do they need now?
