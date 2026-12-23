## Three questions about every attack

Do not learn a list of words. Ask three questions: **How does it get in? What does it want? What stops it?**

| Threat | Gets in by … | Wants to … | Is stopped by … |
| **virus** | a file that you open | spread and do damage | antivirus software, no unknown files |
| **worm** | a gap in the network, by itself | spread fast | updates, firewall |
| **Trojan** | a "free game" that is something else | open a back door | downloads only from trusted sources |
| **ransomware** | mostly an email attachment | lock files and demand money | **backups**, caution |
| **spyware** | hidden in other programs | read along: keys, passwords | antivirus software |
| **phishing** | a fake message | get you to *give away* your password | a careful look |
| **brute force** | the login page | guess the password | long passwords, limited tries |
| **DDoS** | thousands of computers at once | bring down a website | filters, large servers |

::: Virus or worm?
? (a) It spreads through the whole school at night, and nobody touches a computer. (b) It sits in a document and starts when Tim opens it.
A virus needs a host file and a person. A worm needs neither.
= (a) worm (b) virus
:::

## Phishing: the attack on your head

The best lock is no use if you open the door yourself. That is why most attacks begin with a *message*.

```text
From:    support@paypa1-help.com
Subject: URGENT!! Account closed in 2 hours

Dear customer,
click here to confirm your password.
```

**Find the five signs:**

1. The address: *paypa1* with the digit 1, and the wrong ending
2. Pressure: "urgent," "2 hours"
3. No name: "Dear customer"
4. A link instead of "please log in as usual"
5. It asks for a password. No real company ever does that.

*What to do?* Do not click. Type the address of the company yourself, or call them. And tell somebody.

::: But it came from my friend!
? Mia gets a message from Leo: "lol is this you in the video?? [link]." It really came from Leo's account.
Leo's account may have been stolen.
= Ask Leo *in another way* (in person, by phone) before you click.
:::

## How long does guessing take?

A 4-digit PIN: 10 × 10 × 10 × 10 = 10,000 possibilities. A computer needs less than a second. Therefore your phone locks itself after a few tries.

| Password of 8 characters | Possibilities |
| only digits | 100 million |
| only small letters | about 200 billion |
| small, capital, digits | about 200 trillion |
| 12 small letters | about 95 *quadrillion* |

Look at the last row: **longer beats more complicated.** Four random words such as *river-toast-violin-cactus* are strong and easy to remember. (Of course not this one any more.)

Much worse than a short password: *the same* one everywhere. If one site is broken into, all your doors stand open.

**Two-factor authentication** asks for a second proof: something you *know* (password) and something you *have* (phone) or *are* (fingerprint). A thief with only your password stays outside.

## Protection has layers

Think of a castle: ditch, wall, gate guard, locked treasure chest.

- **Firewall:** checks the traffic at the gate, and lets in or blocks. It does *not* look for viruses in your files.
- **Antivirus:** searches files for known malware. It needs new updates all the time, because there are new viruses each day.
- **Updates:** close gaps that attackers already know.
- **Access rights:** students can open a folder, but only the teacher can change it.
- **Backup:** a copy in *another place*. It does not stop an attack, but it makes it harmless.
- **Encryption:** stolen data is useless without the key.

::: What helps here?
? (a) The laptop with patient files was stolen. (b) Ransomware has locked all photos. (c) An employee looks at pay lists that are none of his business.
= (a) encryption (b) backup (c) access rights
:::

## A cipher from Rome

Julius Caesar moved each letter 3 places on: A → D, B → E … Z → C.

!cells plain: H E L L O / secret: K H O O R noidx | Caesar cipher with key 3.

::: Read it
? The key is 5. The secret word is MTZXJ.
Go *back* 5: M → H, T → O, Z → U, X → S, J → E
= HOUSE
:::

There are only 25 keys. You can try them all in some minutes (brute force!). Real encryption has more keys than there are grains of sand on the earth.

## Is hacking a crime?

Breaking into other people's systems is, even "just for fun." But companies *pay* people to look for gaps: **ethical hackers** do penetration tests, **with permission** and a contract. The knowledge is the same. The permission makes the difference.

**A check for your family:** Is there a backup of the photos? Does the phone lock itself? Which account is the most important one? (Hint: the email account. With it you can reset all the other passwords!) Has it got two-factor login?
