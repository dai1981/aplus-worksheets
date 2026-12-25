## The day the hospital went back to paper

In May 2021 criminals got into the computers of the Waikato hospitals. Screens stayed dark. Nurses wrote on paper, operations were put off, patients were sent to other towns. It was **ransomware**: the files were locked, and the attackers wanted money. Nobody in the hospital had done anything unusual. That is what makes this subject serious.

## Who does what?

| Threat | How it gets in | What it does |
| virus | inside a file that somebody opens | copies itself into other files |
| worm | by itself, through a hole in the network | spreads without anybody clicking |
| trojan | "Free game!" | opens a back door |
| ransomware | often by e-mail | locks files and asks for money |
| spyware | with other programs | watches what you type |

::: Virus or worm?
? One Monday, 200 computers in an office are ill. Nobody has opened anything.
= A worm. A virus would have needed 200 people who click
:::

## Which lock for which door?

| Protection | Good against | No good against |
| firewall | strangers knocking from outside | a file that you let in yourself |
| anti-malware | known viruses | a brand-new one |
| updates | holes that are already known | a weak password |
| encryption | a stolen laptop | someone who knows the password |
| access levels | one account doing damage everywhere | the boss's own account |
| backup | ransomware, fire, spilt tea | stolen data that is put online |

No line covers everything. That is why there are **layers**: when one gives way, the next one holds.

::: One layer is missing
? A clinic has a firewall, anti-malware and updates. A nurse loses a laptop with patient records on the bus. What was missing?
= Encryption. Without it, anybody who takes out the disk can read everything
:::

## Counting tries

::: Brute force
? A lock takes 3 small letters. How many are possible? What changes if capitals and digits are allowed too?
= 26 × 26 × 26 = 17 576. With 62 characters: 62 × 62 × 62 = 238 328
? What if instead you take 6 small letters?
= 308 915 776. Length beats variety by a mile
? And if the lock allows only 5 wrong tries?
= Then even 17 576 is far too many to try. That is why accounts lock themselves
:::

## A cipher you can crack

Caesar moved each letter along by the same number. With shift 3, KEA becomes NHD.

```py
word = "KEA"
out = ""
for letter in word:
    out = out + chr((ord(letter) - 65 + 3) % 26 + 65)
print(out)
---
NHD
```

::: Break it
? You find *WXL*. Nobody tells you the shift, but it was small. Try 1, 2, 3, 4.
= VWK, UVJ, TUI, STH. With three it is **TUI**
:::

There are only 25 shifts, so it takes a minute. Modern encryption has more keys than there are grains of sand on every beach.

## The weakest part sits on the chair

Most break-ins begin with a person: somebody in a hurry who presses a link. That does not mean people are stupid. The messages are made by professionals. So the best rule is not "never make a mistake" but: **say it at once**. A clicked link that is reported after one minute costs an hour. After a week it can cost a hospital.

## At home

Find out where the family photos are. Is there a second copy? In another place? Try to get one photo back out of it, today. A backup that nobody has ever tested is only a hope.

## Try it yourself

Make a poster *Three layers for our school*: one for the machines, one for the network, one for people. For each one write what still gets through.
