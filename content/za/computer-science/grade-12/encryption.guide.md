## A lock made of arithmetic

Encryption does not hide a message. Everybody may see it, but nobody can read it without the **key**. *Plain text* in, *cipher text* out, and back again with the key.

!flow Plain text: BRAAI ; Encrypt with key 3 ; Cipher text: EUDDL ; Decrypt with key 3 | The Caesar cipher

Check it: B → E, R → U, A → D, A → D, I → L.

::: And backwards
? Shift 3 was used. What does KDSSB mean?
K goes back 3 to H, D to A, S to P, B to Y.
= HAPPY
:::

At the end of the alphabet you begin again at A: with shift 4, X becomes B.

## Why nobody uses Caesar any more

There are only 25 shifts. Someone with patience tries them all during break. And there is a quicker way: in English *E* is the most frequent letter. If in the cipher text *H* is the most frequent, the shift is probably 3.

::: Break it
? You see WKH FDW. What was the shift?
WKH is a three-letter word at the beginning: perhaps THE.
W → T, K → H, H → E: three back each time.
= 3; *THE CAT*
:::

Modern keys have 128 or 256 bits. Trying them all would take longer than the universe has existed, even with all the computers on earth.

## One key or two

If you and I use the *same* key we have a problem: how do I send it to you without anybody listening in? That is why there are pairs: a **public** key that everyone may have and with which one can only *lock*, and a **private** one that *opens*. Like a letter box: anyone can put something in, only the owner can take it out.

::: Which key?
? You want to send Riaan something secret.
= Encrypt with Riaan’s *public* key. Only his private key opens it.
:::

## Where you meet it every day

| Place | What it protects |
| https, the padlock | the way between you and the site |
| WhatsApp: *end-to-end* | the chat: not even the company can read it |
| VPN | everything you send in a strange network |
| BitLocker, phone lock | the files, if the device is stolen |
| Excel: *Encrypt with Password* | a single file |

The last one is a practical skill for Paper 1: *File → Info → Protect*. Distinguish between a password **to open** and one **to modify**.

::: Protected or not?
? The laptop is encrypted. Lerato leaves it open and unlocked in the library.
= Not protected. Encryption works only when the device is locked or switched off.
:::

## What encryption does *not* do

It does not prevent a file from being deleted. It does not tell you whether the person at the other end is honest: a criminal’s site can also have a padlock. And it does not forgive: **if you lose the key, the data is gone for you as well**. Ransomware uses the same good mathematics, only against you.

## What matters for matric

You need not work out ciphers. The CAT plan speaks of encryption as a *means of protection*, together with the VPN, secure websites and passwords. A typical question: *“Explain how encryption protects data on a stolen flash drive. (2)”*

::: The answer
= The data has been scrambled (1) and cannot be read without the key or password (1).
:::

If the shifting was fun, have a look at Information Technology or Mathematics after school: that is where such people are wanted.

## The Caesar disc

Cut out two circles of cardboard, one a finger’s width smaller, write the alphabet round each and pin them together in the middle. Agree on a key with a friend that changes daily: Monday 1, Tuesday 2 … Send each other a message each day for a week, on paper. On Friday give one to a third person *without* the key and time how long it takes to crack it. Then you know from experience what a brute-force attack is.
