## Crocodile rules

In the Top End there are signs at every river. Nobody says: *One sign's enough.* There are the sign, the fence, the trap, the ranger, and you yourself keep five metres from the water. If one thing fails, the next one's there. In security that's called **defence in depth**, and a network needs it just the same.

## What's lurking in the water?

| Attack | In short | Weak point |
| **malware** | a program that does harm | you open it |
| **social engineering** | someone's nice, urgent or official | trust |
| **brute force** | tries out all passwords | short passwords |
| **denial of service** | so many requests that nobody else gets through | limited power |
| **interception** | listens in on the way | unprotected Wi-Fi |
| **SQL injection** | types commands into an input field | careless programmers |

::: Which one is it?
? a) At 8 pm the ticket shop suddenly gets two million requests a second. b) *"Hi, IT here, we need your code just quickly."* c) The log shows 40,000 wrong logins with *admin* in one night. d) On the café Wi-Fi somebody records everything.
= a) denial of service b) social engineering c) brute force d) interception
:::

## Malware has families

**Virus:** hangs on to a file and needs you to open it. **Worm:** spreads by itself through the network. **Trojan:** says it's a game. **Ransomware:** locks your files and wants money. **Spyware:** writes down what you type.

::: Why's a worm more dangerous for a company than a virus?
= Nobody has to click. One night's enough for all the computers
:::

## How long does brute force take?

Suppose: 10 billion tries a second (a stolen list, tried at home).

::: 8 small letters
26⁸ is about 209 billion
= 21 seconds
:::

::: 12 characters from 70 different ones
70¹² is about 1.4 × 10²²
= about 44,000 years
:::

Length beats special signs. But: against phishing, even 40 characters don't help, because you type them in yourself. That's what a **second factor** is for. And an online login should lock after a few wrong tries.

## The fences

::: What helps against what?
? 1 firewall · 2 encryption · 3 access levels · 4 anti-malware · 5 training · 6 lock on the server room
a) an intern deletes all the pays b) a program from outside knocks on an open door c) data's caught on the way d) someone pulls out the hard disk e) a trojan in an attachment f) a call from "the boss"
= a3, b1, c2, d6 (and 2!), e4, f5
:::

A firewall checks what wants in and out. It doesn't clean up what's **already** inside.

## Little by little

**Least privilege:** everyone's allowed only what they need. The canteen's till doesn't have to see the students' marks. If it's hacked, that's all there is to get.

## Hired burglars

In a **penetration test** a company pays someone to break in, **with a contract**. She finds the hole, writes a report, and it's closed.

::: The same thing without a contract?
= A crime, even with good intentions. If you find a hole: don't try it any further, report it
:::

## SQL injection, seen from the defence

If a program just sticks your input into a command, your text can become a **command**. The cure's boring and works: never glue, always hand over as a parameter, and check the input.

## Your crocodile sign

Choose: a dentist's, a surf club, a school. Write down the three things that would hurt most if they were gone, public or changed. For each one: who might want it? Which **two** independent fences do you build? What does it cost, and who's annoyed by it? Then try to get past your own plan on paper.
