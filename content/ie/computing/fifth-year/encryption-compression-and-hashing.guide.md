## Three things that are often thrown into one pot

| | Encryption | Hashing | Compression |
| What for? | keep it secret | check it or compare it | make it smaller |
| Is there a way back? | yes, with the key | **no** | yes (lossless) or nearly (lossy) |
| Is a key needed? | yes | no | no |
| Typical use | https, chats | passwords, downloads | zip, photos, music |

If you can fill in this table from memory, half of the questions are answered. The Leaving Certificate asks about privacy, security and about how data is stored. The details of the ciphers go a bit further.

## The problem with the key

With **symmetric** encryption the same key locks and unlocks. That is very quick. But how do you get the key to someone whom you have never met, while others are listening? If you send it, they have it too.

**Asymmetric** encryption, found in the 1970s, solves this with *two* keys that belong together. What one of them locks only the other can open. The **public key** is given to everybody. The **private key** never leaves your device.

Imagine an open padlock that you hand out by the hundred. Anybody can put a letter in a box and snap it shut. Only you have the key.

::: Aoife writes to Brian
? Which key does she use?
Brian’s *public* key: she has it, everybody has it.
To read it, he needs Brian’s *private* key: only he has it.
= Lock with the receiver’s public key. Never with your own private one: that anyone could open.
:::

That last remark has a use, though. If Aoife locks something with her *private* key, everybody can check with her public one that it came from her. This is the idea of a **digital signature**.

Asymmetric methods are slow. So in https they are used only for a moment, to agree on a symmetric key. From then on the quick method does the work.

## Vernam: the cipher that cannot be broken

XOR gives 1 when the two bits are *different*.

!cells noidx text: 1 0 1 1 0 0 1 0 / key: 0 1 1 0 1 0 1 1 / sent: 1* 1* 0* 1* 1* 0* 0* 1* | XOR in every column. Do it again with the same key, and the text comes back.

```py
text = 0b10110010
key = 0b01101011
sent = text ^ key
print(format(sent, "08b"))
print(format(sent ^ key, "08b"))
---
11011001
10110010
```

It is provably unbreakable. Why? For any message of the same length there is a key that would turn the captured text into it. *ATTACK* and *PICNIC* are equally possible, so guessing gets you nowhere. But it holds only if the key is **truly random**, **as long as the message**, **used just once** and **kept secret**. If you use it twice, the secret begins to leak. For daily life that is far too much trouble.

## Hashing: a fingerprint

A hash function turns any amount of data into a short value of fixed length.

- The same input always gives the same hash.
- The smallest change gives a completely different one.
- From the hash you cannot work back to the input.

A sensible website does not know your password. It stores only the hash. When you log in, it hashes what you have typed and compares. So if a site can *send you your old password*, it has stored it wrongly.

And if thieves steal the list of hashes? They hash millions of common passwords and look for matches. Against this a random piece, the **salt**, is added to each password first. Then two people with the same password have different hashes.

A very simple hash, only to see the idea:

```py
def tiny_hash(word):
  total = 0
  for c in word:
    total = total * 31 + ord(c)
  return total % 1000

print(tiny_hash("tide"), tiny_hash("tied"), tiny_hash("tide"))
---
862 892 862
```

With only 1,000 values two words will soon share one. That is a **collision**. Real hash functions such as SHA-256 have more possible values than there are grains of sand on Earth.

## Compression

**Run-length encoding** writes how many and what: 0001111 becomes 30 41. It pays only with long runs.

**Dictionary coding** gives each word or pattern a number. *to be or not to be* becomes 1 2 3 4 1 2, with the list 1 = to, 2 = be, 3 = or, 4 = not. The list has to be sent too. So it is not worth it for one line, but it is for a book.

Both are **lossless**. JPEG and MP3 are **lossy**: small, but what was left out is gone.

Which comes first if you want to do both? *Compress, then encrypt.* Encrypted data looks like pure noise, and in noise there are no repeats that could be saved.

## Should there be a back door?

From time to time governments ask for a spare key to encrypted chats, so that the police can read what criminals write. Those against it say that a door for the good is also a door for the bad, and that journalists and victims of violence need the protection. Collect two arguments for each side. In the exam it is not your opinion that counts but your reasons.

## Check yourself

1. Text 1100, key 1010. What is sent in a Vernam cipher?
2. Why must a password be hashed and not encrypted?
3. Somebody sends you a file and its hash. What can you do with it?

*Answers: 1. 0110. 2. What is encrypted can be decrypted by anyone who gets the key. A hash has no way back. 3. Hash the file yourself. If the values agree, it has not been changed on the way.*
