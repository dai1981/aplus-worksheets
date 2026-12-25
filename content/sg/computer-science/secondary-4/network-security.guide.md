## An SMS at 7.42 am

> SingPost: Your parcel is on hold. Pay $1.20 today or it will be returned: sg-post-pay.example

You are half awake and you do expect a parcel. That is exactly the plan. Millions of messages are sent, and for a few readers the story fits by chance. No firewall was broken. The door was opened from inside, by a person.

The syllabus puts it like this: **human behaviour** is a part of security. So this unit has two halves, the tricks and the habits.

## Security or privacy?

- **Security** protects data against people who have no right to them.
- **Privacy** is about who may know what about you, even if nobody breaks in.

A shop that keeps your address in a well locked database, and then sells it, has good security and poor privacy.

## The threats you must know

| Threat | How it works | First defence |
| phishing | a false message lures you to a false site | do not tap, open the app yourself |
| pharming | you type the right address and still land on a false site | check for https and the lock, keep the system updated |
| spyware | secretly records what you do | anti-malware software |
| adware | shows unwanted advertisements | install only from official stores |

Phishing and pharming rhyme but differ. Phishing needs a bait. In pharming the way to the site has been changed, by malware or a manipulated address service, so you did nothing visibly wrong.

**Cookies** are not malware. They are small text files that a site leaves in your browser, for example to keep you logged in. They become a privacy matter when advertisers follow you from site to site with them.

## The defences, and what each cannot do

- **Anti-malware program**: finds and removes malicious software. Needs updates, because new malware appears every day.
- **Firewall**: checks the traffic at the border and blocks what the rules forbid. It does not search your disk for viruses.
- **Encryption**: turns data into something unreadable without the key. It does not stop anyone from *taking* the data, but the thief gains nothing.
- **Passwords and access rights**: decide who gets in and how far.

::: One threat, one measure, one reason
? A nurse loses a laptop with patients’ records in a taxi. What would have limited the damage?
the finder has the device: a firewall is no help
the data must be unreadable
= Encryption of the drive, because without the key the records cannot be read
:::

::: Another one
? Staff in an office keep opening attachments called invoice.exe.
this is behaviour, not a missing machine
training to recognise such mails
and as a second layer: anti-malware software
= Train the staff, because the first step is made by a person
:::

## A small experiment with keys

Encryption can be as simple as shifting letters. How safe is it?

```py
def shift(text, key):
  out = ""
  for ch in text:
    out = out + chr((ord(ch) - 65 + key) % 26 + 65)
  return out

secret = shift("MERLION", 5)
print(secret)
print(shift(secret, -5))
---
RJWQNTS
MERLION
```

There are only 25 useful keys, so a program tries them all before you blink. Real encryption works with so many keys that trying is hopeless. The same reasoning explains long passwords: each extra character multiplies the work of the attacker.

## The law

The **PDPA** obliges organisations to protect the personal data they hold, to ask for consent and to say what they are for. Entering an account that is not yours is an offence under the **Computer Misuse Act**, even if you only wanted to look.

## Words beyond K349

The questions above also mention brute-force attacks (trying all passwords), denial of service (flooding a server), penetration testing (attacking your own system to find its holes) and SQL injection. They are good general knowledge, but the SEC paper does not list them.

## Five habits

1. A bank never asks for your OTP or password. Nobody does.
2. In a hurry? Then wait. Urgency is the commonest tool of a scammer.
3. Different passwords for different accounts, and two-factor authentication.
4. Update when the device asks.
5. If unsure, call the ScamShield helpline 1799 or ask somebody at home. It has happened to clever people.
