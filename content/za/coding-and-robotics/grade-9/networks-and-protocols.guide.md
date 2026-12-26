## Rules so that nobody talks at the same time

In a good meeting there is a rule: who has the stick may speak. Networks need rules of this kind too, only thousands of times a second. A set of such rules is a **protocol**: how do we begin, who sends when, what do we do if something is lost, how do we stop?

## Who does what

| Protocol | Task | Picture |
| IP | writes the address | the envelope |
| TCP | numbers, checks, asks again | the registered letter |
| HTTP / HTTPS | web pages, without/with a lock | the order at a shop |
| SMTP | sends mail | the post box |
| POP, IMAP | fetch mail | the box at your gate |
| FTP | whole files | the removal van |
| Ethernet | rules on the cable | the road |
| Wi-Fi | rules in the air | the footpath |

Memory aid: **S**MTP **s**ends. **P**OP **p**ulls it down and usually removes it from the server; IMAP leaves it there.

::: Two protocols for one mail
? Grandpa writes from his computer, you read on your phone and later on the laptop.
= SMTP sends it, IMAP brings it to both of your devices
:::

## In layers

So that nobody has to know everything, the tasks are stacked. The browser does not care whether you have fibre or Wi-Fi. The Wi-Fi chip does not care whether it is transporting a love letter or a football result.

!steps Application: HTTP, SMTP ; Transport: TCP ; Internet: IP ; Link: Ethernet, Wi-Fi | Each layer talks only to its neighbour

::: Which layer?
? A new kind of cable is invented. What has to be changed?
= only the link layer; browser and mail go on as before
:::

## Star or mesh

In a **star** everything hangs on the switch in the middle. Cheap, clear, but if the middle dies all is quiet. In a **mesh** each device passes messages on. If one fails there is a detour.

::: Which shape?
? Twenty sensors measure soil moisture on a farm of two kilometres’ length. Each radio reaches only 200 m.
From the far end nobody reaches the middle directly.
= a mesh: each sensor hands on the message of its neighbour
:::

Swarms of small robots work just like this. One needs to know only its neighbour, and yet the news gets round.

## Bluetooth, Wi-Fi or cellular for the robot?

| | Reach | Good for |
| Bluetooth | one room | remote control by phone |
| Wi-Fi | one building | camera picture, web page |
| cellular | wherever there is signal | tracker on a vehicle |

A camera needs a lot of data, a “forward” very little. And whoever sends much empties the battery.

::: Choose
? A collar for cattle in the Eastern Cape sends its position twice a day.
= cellular, or a slow long-distance radio: little data, great distance
:::

## A tiny protocol of your own

A robot and a laptop agree: every message begins with `<`, ends with `>`, and carries a check number: the length of the text.

```py
def check(message):
    if message[0] != "<" or message[-1] != ">":
        return "broken"
    text, number = message[1:-1].split(",")
    if len(text) == int(number):
        return text
    return "please repeat"

print(check("<LEFT,4>"))
print(check("<LEF,4>"))
---
LEFT
please repeat
```

That is what TCP does in principle: it *notices* the mistake and asks again.

::: Does it notice everything?
? LEFT becomes LIFT on the way: `<LIFT,4>`.
The length is still right.
= No. A better check number would have to depend on the letters themselves.
:::

## Whispering with rules

First play the ordinary game of whispering in a circle and laugh at the result. Then invent rules until a sentence of ten words comes through **without any mistakes**: repeat it back? Number the words? Say how many there are? Each group writes its protocol on a card. Test it with music playing loudly. Which group needs the least time and still gets no word wrong? Compare the winner’s card with the table above: which real protocol have you reinvented?
