## Why pilots say "Roger"

Two people on a radio need rules. Say who you are. Say "over" when you have finished. Repeat important numbers. Without these rules both would talk at once.

That is a **protocol**. Not a device, not a program: an **agreement**. Because all keep to it, a phone from Korea can read a page from a server in Cardiff.

::: A protocol for a knock-knock joke
? Which message must come after "Knock, knock"? What happens if the other says "Come in"?
= "Who’s there?" Otherwise the exchange breaks off. It is the same with computers: a wrong answer, and nothing goes on
:::

## A shaking of hands

Before TCP sends any data, it makes sure that the other side is there:

> **A:** Can you hear me? /
> **B:** Yes. Can you hear me? /
> **A:** Yes. Then let’s start.

Then each packet is confirmed. If there is no answer, it is sent again.

::: Is that always a good thing?
? In a live video call one packet gets lost. Should it be sent again?
= No: by the time it came, the moment would have passed. For calls and games there is another protocol, **UDP**, which just sends. Better a crackle than a pause
:::

## Who does what?

| Protocol | Job | Picture |
| **IP** | addresses, and finding the way | the address on the envelope |
| **TCP** | cutting up, numbering, checking | the recorded delivery |
| **HTTP / HTTPS** | asking for web pages and getting them | the order form, open or sealed |
| **SMTP** | *sending* email | the postbox |
| **IMAP** | reading email, which stays on the server | a pigeonhole you look into |
| **POP** | fetching email, often removing it from there | a pigeonhole you empty |
| **FTP** | moving files | the removal van |

::: SMTP: a memory aid
= *Send Mail To People*
:::

::: IMAP or POP?
? You read your mail on phone, laptop and at school.
= IMAP. With POP the messages would be on the device that fetched them first
:::

::: A chain
? You write an email at home; Gran reads it in her browser. Put in order: IMAP / HTTPS, SMTP, TCP/IP
= SMTP carries it to the server and on to Gran’s server; she reads it by HTTPS (in an app it would be IMAP); and TCP/IP works underneath in every step
:::

## Layers: everyone has one job

!draw 440 190 ; r 40 10 360 36 L+K 6 ; r 40 52 360 36 Y+K 6 ; r 40 94 360 36 T+K 6 ; r 40 136 360 36 H+K 6 ; t 220 34 "application: HTTP, SMTP, IMAP" 15 ; t 220 76 "transport: TCP, UDP" 15 ; t 220 118 "internet: IP" 15 ; t 220 160 "link: cable, Wi-Fi" 15 | When sending, the message goes down; at the other end it goes up again.

::: What is the good of it?
? Your school replaces all cables by Wi-Fi. Must the browser be rewritten?
= No. Only the lowest layer changes. The others notice nothing
:::

## Star or mesh?

!net S=110,90,Switch A=40,30 B=180,30 C=40,150 D=180,150 P=300,40 Q=400,40 R=300,140 T=400,140 S-A S-B S-C S-D P-Q P-R P-T Q-R Q-T R-T 450x180 | Left a star, right a full mesh

| | Star | Mesh |
| a cable breaks | one device is off | there is another way |
| the middle fails | all are off | there is no middle |
| cables | few | many |

::: How many cables does a full mesh need?
? With 4 devices 6. With 10? Each one is joined to all the others, but every cable counts for two.
10 × 9 ÷ 2 = 45
= 45. A star with 10 devices needs just 10
:::

::: Where do you find a mesh?
= On the internet itself, between the big routers; and in many homes, where little Wi-Fi boxes pass the signal on from room to room
:::

## MAC and IP: name and address

- The **MAC address** was given to the network card in the factory: 48 bits, in hex. It is used *inside* a LAN.
- The **IP address** depends on where you are. At home another one than at school.

::: Compare with yourself
= MAC: your fingerprint. IP: where you are staying at the moment
:::

::: Running out
? An IPv4 address has 32 bits. How many are there? Why is this not enough?
2 to the power of 32 is about 4.3 thousand million.
= There are over 8 thousand million people, and many have several devices. That is why there is **IPv6**, with 128 bits
:::
