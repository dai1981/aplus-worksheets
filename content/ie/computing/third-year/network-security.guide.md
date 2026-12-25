## Four walls on a cliff

On Inis Mór stands Dún Aonghasa, a stone fort above the sea. Its builders did not trust one wall. There are several, one inside the other, and in front of them thousands of sharp stones set on end so that nobody could rush in. If one line failed, the next still stood.

Security people today call this **defence in depth**. No single measure is good enough. For every kind of attack you want at least one wall that stops it, and one more in case it does not.

## Which wall for which attack?

| Attack | What the attacker does | What helps most |
| malware | gets a harmful program to run | anti-malware, updates |
| phishing | asks you, politely or urgently | knowledge, two-factor authentication |
| brute force | tries every password | long passwords, a lock after five tries |
| denial of service | sends so many requests that nobody else gets through | firewall, spare capacity |
| data interception | listens on the line | encryption |
| SQL injection | types commands into a form | input validation |
| a stranger in the server room | carries the disk away | a lock, a camera, encryption |

Cover the right-hand column and say it aloud. Most questions on this topic are that table in disguise.

## One attack from close up: SQL injection

A theatre lets members type in their name. Behind the form the program glues the name into a query:

```sql
SELECT seat FROM members WHERE name = 'Orla';
```

Now somebody types, in place of a name, `x' OR '1'='1`. The query becomes

```sql
SELECT seat FROM members WHERE name = 'x' OR '1'='1';
```

One equals one is true for *every* row, so the page shows all members. No password was broken. The program mistook **data** for **commands**.

Two repairs. *Input validation* lets only letters, spaces, hyphens and apostrophes through. But stop: Irish names such as O’Brien contain exactly that dangerous sign, so banning it would lock out half of Clare. The better repair is to hand the name over separately, so that the database never reads it as part of the command. Programmers call this a parameterised query.

## The easiest way in is a person

**Social engineering** means tricking people, not machines. The signs hardly change:

- it is *urgent*: “within the next hour”,
- it plays on fear, on greed or on kindness,
- it wants you to do something *unusual*: a link, a code, a gift card,
- the sender is nearly right. Read the address letter by letter, from the right: what stands just before the last dot is the true owner.

What should you do? Do not click. Go to the site yourself, or ring a number that you already have. If it was too late: change the password at once, tell someone, and tell the bank if money is involved. Being ashamed helps only the attacker.

## Worm, virus, trojan: the difference

::: Which is which?
? Ask how it gets around.
A **virus** hangs on to a file and needs somebody to open it.
A **worm** travels by itself through the network.
A **trojan** pretends to be something useful. You let it in yourself.
**Ransomware** describes the aim: it locks your files for money.
**Spyware** watches quietly.
= The first three say *how it comes*, the last two *what it wants*. One program can be both.
:::

## How long would guessing take?

```py
letters = 26
for length in (4, 6, 8, 12):
  print(length, letters ** length)
---
4 456976
6 308915776
8 208827064576
12 95428956661682176
```

A quick machine that tries a thousand million a second needs less than a second for six small letters, about three and a half minutes for eight, and three years for twelve. **Length beats odd signs.** Three or four words that have nothing to do with each other are long *and* easy to remember. But not a line from a song, for attackers have lists of those.

## Hired to break in

In **penetration testing** an expert attacks a system *with written permission*, to find the holes before others do. Without the permission exactly the same actions are a crime. If you want to practise, use the sites that were built for it.

And give people only the rights they need. If the person who sells ice cream at the theatre can see every member’s address, the next stolen password will cost more than it had to. That is the point of **user access levels**.

## Check yourself

1. Someone listens to the Wi-Fi in a café. Which single measure protects your message?
2. Does a firewall find a virus on a USB stick?
3. Which is stronger: `P@ss1` or `kettle-otter-violin-snow`? Why?

*Answers: 1. Encryption. 2. No. It checks what comes through the network. That is a job for anti-malware software. 3. The second, because it is far longer and not a common pattern.*
