## Three things that look alike

All three turn data into a jumble. The question is whether, and by whom, it can be undone.

| | Undo it? | Purpose |
| compression | yes (lossless), partly (lossy) | smaller |
| encryption | yes, with the key | secret |
| hashing | **no** | a fingerprint: compare, find |

::: In which order?
? You want to compress *and* encrypt a file.
= First compress. An encrypted file looks random: it has no patterns left that could be compressed
:::

## Vernam: perfect, and impractical

::: Encrypt "HI"
H 1001000, I 1001001
Key 0110101 1100011
H: 1001000 ⊻ 0110101 → 1111101
I: 1001001 ⊻ 1100011 → 0101010
= Decrypt: XOR with the same key again
:::

### Why does XOR undo itself?

(M ⊻ K) ⊻ K ≡ M ⊻ (K ⊻ K) ≡ M ⊻ 0 ≡ M

### Why is it unbreakable?

For *every* possible plain text of the same length there is a key that would produce exactly this cipher text. All of them are equally likely. Even with endless time the attacker can’t tell which is right.

The price: the key must be (1) **truly random**, (2) **as long as the message**, (3) used **once only**, (4) handed over safely.

::: What if it is used twice?
? C1 = M1 ⊻ K, C2 = M2 ⊻ K. The attacker works out C1 ⊻ C2.
= M1 ⊻ M2: the key has dropped out! From two such texts laid over one another you can guess both. In the 1940s Soviet messages were partly read because key pages had been used twice
:::

## Asymmetric, as a matter of numbers

RSA rests on this: multiplying is easy, taking apart is hard.

::: Feel it
? a) 61 × 53 b) Which two primes give 3,599?
61 × 53 = 3,233
59 × 61 = 3,599
= a took you seconds, b minutes. With primes of 300 digits each, b would take longer than the universe has existed
:::

### Two uses of one pair of keys

- **Secrecy**: lock with the *recipient’s public* key.
- **Digital signature**: encrypt the hash of the message with the *sender’s private* key. Anybody can check it with the public one, and thus knows: it comes from them, and hasn’t been changed.

::: Which key?
? The bank wants to prove that a message really comes from it.
= Its own private key
:::

::: Combine
? A browser and a shop: who does what?
= Asymmetric encryption for the exchange of a session key, symmetric encryption (fast) for everything after. A certificate proves whose public key it is
:::

## Hashing: a mincer

You can make mince out of meat, but no meat out of mince.

**What makes a good hash function?** The same input always gives the same value. Quick to work out. A tiny change changes everything. Hard to find two inputs with the same value. The output is always of the same length.

### Passwords

The server stores only the hash. When you log in, it hashes what you type, and compares.

::: Why a "salt" too?
? Two people have the password *liverpool1*.
= Without salt they have the same hash, and a thief who has worked out hashes of common passwords beforehand (*a rainbow table*) reads them off. With a random addition for each person, all are different
:::

### Hash tables

!cells – 61 42 – – 85 – 17 – 29 | Address = number MOD 10 (index 0 to 9)

::: Put in 71 (linear probing)
71 MOD 10 = 1: taken. 2: taken. 3: free
= At index 3. When searching you go the same way: 1, 2, 3
:::

::: And why must you be careful when deleting?
? You remove 42 from place 2. Then you look for 71.
= At 1 there is 61, at 2 nothing: "Not there!", though it is at 3. So a deleted place gets a **marker**, instead of simply being empty
:::

## Dictionary coding in detail

*"the rain in the plain in the lane"*

| 1 the | 2 rain | 3 in | 4 plain | 5 lane |

::: As numbers
= 1 2 3 1 4 3 1 5
:::

::: When does it pay off?
32 characters × 8 bits = 256 bits
8 numbers × 3 bits = 24 bits, but the dictionary is needed too: 18 letters × 8 = 144 bits
24 + 144 = 168
= Yes, just: 168 instead of 256 (plus a little for the gaps). With a whole book the dictionary hardly counts any more
:::
