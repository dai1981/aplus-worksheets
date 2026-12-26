## Millions of records gone

In the spring of 2022 a big Australian phone company, and a few weeks later a health insurer, had to tell millions of people: *Strangers have copied your data.* Names, birthdays, licence numbers, medical details. Nobody had broken a window. Since then many people have asked: how do these things happen? And what can **I** do?

## Who's who among the pests

| Name | Think of | How it spreads |
| virus | a tick | clings to a file, you carry it on |
| worm | cane toads | spreads **by itself** through networks |
| trojan | a gift with something in it | looks useful, you install it yourself |
| ransomware | a kidnapper | locks your files and wants money |
| spyware | someone behind the curtain | listens, records keys |

::: Which one?
? a) A free game also sends your passwords somewhere. b) Over the weekend all 300 computers are infected, nobody clicked anything.
= a) a trojan (with spyware in it) b) a worm
:::

## The door is a person

The best lock is no help if somebody opens. That's **social engineering**: not the machine is tricked but the human being.

- *"Hi, this is IT. I just need your password for a moment."*
- A USB stick in the car park with *Salaries* written on it.
- Someone with a big box who asks you to hold the door open.

::: What would you say to the person with the box?
= "Happy to help. Who are you here to see? I'll ring them." Friendly, but he doesn't slip in
:::

## Trying them all

A **brute-force attack** tries every possibility. Only letters a–z, 8 long: 26⁸, about 209 billion. Sounds a lot; a fast computer needs only seconds or minutes. With 12 letters it's 26⁴ = 456,976 times as long.

::: What's better: *P@s5w0rd* or *wattle bicycle thunder spoon*?
= The second. **Length** beats clever signs. And everyone knows the @-for-a trick, the programs do as well
:::

## Onion skins

No protection is enough by itself. That's why there are layers:

!flow filter ; person_who_thinks ; updates ; backup | What gets through one is stopped by the next.

::: Which layer helps with ransomware, even if all the others have failed?
= The **backup**: wipe, put the copy back, don't pay. (If the copy wasn't plugged in at the time!)
:::

::: What does a firewall do, and what doesn't it?
= It checks what comes in and goes out through the network. It does **not** remove a virus that's already in
:::

**Updates** close holes that are already known to everyone, including the attackers. *Later* is a risky button.

## After a leak

1. Change the password, and everywhere else you used the same one.
2. Turn on two-factor.
3. Be suspicious of calls that know your birthday: that's now for sale. Real help is at **cyber.gov.au**.

## May I try it out?

Trying to get into a system that isn't yours is a crime in Australia, even if you don't damage anything. People who may do it have a contract: **penetration testers**. If you find a hole at school, tell the teacher. That's how careers begin.

## Red against blue

In fours: two **red** (attackers) write down on paper five ways to get at the marks in a school. No real trying! Two **blue** (defenders) think up a layer against each one. Then discuss: which attack was cheapest? Which defence costs nothing? Usually both have to do with people and not with technology.
