## What do we want to protect? C – I – A

- **Confidentiality:** only the right people can *read* it.
- **Integrity:** nobody has secretly *changed* it.
- **Availability:** it is *there* when you need it.

Every attack hits at least one of these three goals.

::: Which goal?
? (a) A flood of requests: the web shop is down on Black Friday. (b) Somebody listens in the café Wi-Fi. (c) A student changes his grade in the system.
= (a) availability (b) confidentiality (c) integrity
:::

## The attacks, sorted by weak spot

**The weak spot is a human being: social engineering**

- *Phishing:* mass mail with bait. *Spear phishing:* aimed at one person, with real details from social media.
- *Pretexting:* "Hello, this is IT, we need your password for a test."
- *Tailgating:* walking through the door behind somebody with a box in your hands. Who would not hold it open?

**The weak spot is the program**

- *SQL injection:* commands in an input field
- *Unpatched gaps:* a hole that has long been known, but nobody installed the update

**The weak spot is the password**

- *Brute force:* try everything
- *Dictionary attack:* try the most common ones first (123456, password, qwerty)
- *Credential stuffing:* stolen passwords of site A are tried on site B

**The weak spot is the line**

- *Interception:* reading packets along the way
- *DoS and DDoS:* so much traffic that nobody else gets through. The computers used often belong to unsuspecting people, whose devices have been infected (*botnet*).

::: What was that?
? In the morning all files in a clinic have the ending .locked, and a note demands Bitcoin. An employee had opened "Invoice.pdf.exe."
= Ransomware (malware) that came in by phishing. Look at the ending: .exe is a program, not a PDF.
:::

## SQL injection from the inside

The page builds its query like this:

```text
SELECT * FROM users
WHERE name = '[input]'
AND pin = '[input]'
```

The programmer expected a name. But if the input itself contains a quotation mark and a piece of a condition, the meaning of the whole query changes, and the check of the PIN can be switched off.

**Defense:** placeholders (*parameterized queries*), validation of the input, and a database user with as few rights as possible.

## The defense, sorted by time

| Before | During | After |
| penetration test | firewall blocks | backup brings back |
| updates | anti-malware finds | logs show what happened |
| training | alarm on strange logins | change passwords |
| access levels, encryption | account is locked after 5 tries | inform the people affected |

::: Fits or does not fit?
? "To protect ourselves from phishing, we install a firewall." What do you say?
The mail comes in the permitted way, and the *human* clicks.
= Wrong tool. Better: training, spam filters, two-factor login.
:::

## How long does your password last?

Multiply the number of characters by itself once for each place: with 26 letters and 8 places that is 26^8. Suppose an attacker tries 10 billion per second.

| Password | Combinations | At most |
| 8 small letters | 2 × 10^11 | 21 seconds |
| 8 of all 94 characters | 6 × 10^15 | 7 days |
| 12 of all 94 | 5 × 10^23 | more than a million years |

One more character multiplies the time by 94. **Length wins.**

But the best math is no help with *Summer2026!* It fulfills all the rules, and it stands in every attacker's list. Good: a password manager with random ones, or several words that do not belong together.

::: Why are salts good?
? A server stores not the password but its hash. Two users both have "sunshine." What would the thief of the list see?
Twice the same hash. Then he knows both at once.
= That is why a random piece (*salt*) is added for each user before hashing. Now they look different.
:::

## Penetration tests

- **White box:** the testers know the system: like a disloyal employee.
- **Black box:** they know nothing: like an attacker from outside.

Without a *written permission* the very same action would be a crime (CFAA). In the end there is a report: what was found, how bad is it, how can it be fixed?

## The least that is necessary

**Principle of least privilege:** everybody gets only the rights that they need for their work.

::: Set the rights
? Teacher, student, parent, secretary: who may do what with a grade?
= Teacher: read and write (own classes). Student: read (own). Parent: read (own child). Secretary: read, perhaps print. Nobody needs "all."
:::

If an account is stolen, the damage is only as large as its rights.

## Security has a price

Three passwords, a code, and a fingerprint for the lunch menu? People would find a way around it. (The note on the monitor!) So one always weighs: **How valuable is it? How likely is an attack? What does the protection cost, in money and nerves?**

**Plan it:** a doctor's office with four PCs, patient files, and an online calendar asks you for advice. Name the three greatest dangers, one measure against each, and explain what you would do *first* with a budget of only $500.
