## Three things people mix up

| | Purpose | Can you get the original back? |
| encryption | nobody else can read it | yes, with the key |
| compression | it takes less room | lossless yes, lossy no |
| hashing | prove that it’s the same | **no**, never |

If a website can send you your *old* password by email, it didn’t hash it. That’s a reason to leave.

## The key problem

With **symmetric** encryption, both sides use the same key. It’s fast. But how do you give the key to someone in Thunder Bay whom you’ve never met? If you can send the key safely, you could have sent the message safely.

**Asymmetric** encryption solves this with a pair of keys. Imagine that Aya hands out open padlocks to everybody. Anybody can snap one shut on a box. Only Aya has the key.

| Aim | Which key locks? | Which key unlocks? |
| only Aya can read it | Aya’s **public** key | Aya’s **private** key |
| everybody can check that it’s from Aya: a signature | Aya’s private key | Aya’s public key |

Real connections, such as the lock in your browser, use both. The slow pair of keys is used only to agree on a secret. After that a fast symmetric key does the work.

## Vernam: the cipher nobody can break

Every bit of the message is combined with one bit of the key by XOR: equal gives 0, different gives 1.

!cells message: 0 1 0 0 1 0 1 1 / key: 1 1 0 1 0 0 1 0 / secret: 1* 0* 0* 1* 1* 0* 0* 1* noidx

::: How does the receiver read it?
? XOR the secret 10011001 with the same key 11010010
1⊻1, 0⊻1, 0⊻0, 1⊻1, 1⊻0, 0⊻0, 0⊻1, 1⊻0
0 1 0 0 1 0 1 1
= The message is back
:::

It is perfectly safe, but only if the key is truly random, as long as the message, secret, and **used only once**. If a key is used twice, the two messages can be compared and it falls apart. Nobody can carry around so many keys, so it’s rare in practice.

Ontario has a place in this history. During the Second World War a radio station called *Hydra* stood at Camp X, on the shore of Lake Ontario between Whitby and Oshawa. It passed on coded messages between Canada, Britain and the United States.

## Hashing: a fingerprint of the data

A hash function makes a short value of fixed length out of any amount of data. Change one letter, and the result is completely different.

```py
import hashlib
for word in ["Kingston", "kingston"]:
    print(hashlib.sha256(word.encode()).hexdigest()[:16])
---
5a439488e3706747
7b8ad5d2420b1c7d
```

When you log in, the site hashes what you typed and compares it with the stored hash. The site itself doesn’t know your password.

But if two people choose *hockey123*, they get the same hash, and attackers have long lists of such hashes. So the site first adds a random **salt**, a different one for each person. Then the same password gives two different fingerprints.

| Threat | What helps |
| lists of ready-made hashes | a salt for each user |
| trying billions of passwords | a hash function that is slow on purpose, and a long password |
| the same password on five sites | a password manager |

## Lossless: say it more briefly

**Run-length encoding** counts repeats. A scanned page with much white shrinks a lot, a photo of a forest gets *longer*.

```py
def rle(s):
    out = []
    i = 0
    while i < len(s):
        n = 1
        while i + n < len(s) and s[i + n] == s[i]:
            n += 1
        out.append(str(n) + s[i])
        i += n
    return "".join(out)

print(rle("WWWWWWBBWWWW"))
print(rle("WBWBWB"))
---
6W2B4W
1W1B1W1B1W1B
```

**Dictionary coding** gives a number to whatever appears often. In “the snow on the road, the snow on the roof” the words *the*, *snow* and *on* are stored once and then only pointed to. ZIP files work in this way.

Lossy compression throws away what people hardly notice: tiny differences of colour in a JPEG, soft notes beside loud ones in an MP3. You’d never do that to a program or to a bank statement.

## First compress, then encrypt

Good encryption makes data look like pure chance, without any pattern. Compression *needs* patterns. So the order matters:

!flow Message ; Compress ; Encrypt ; Send

If you do it the other way round, the file doesn’t get any smaller.

## Think it over

Some politicians, in Canada as elsewhere, would like the police to be able to read encrypted chats with a court order. Many experts answer that a back door for the police is a door for everybody. Write down the strongest argument for each side, in two sentences, and use the words *key*, *asymmetric* and *trust*. Only then say what you think yourself.
