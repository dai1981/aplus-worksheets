## "Over."

On outback radio only one person can speak at a time. So people have agreed: *press the button, say who you are, speak, say "over", let go.* If nobody kept to it, there'd be nothing but crackling. Such an agreement is called a **protocol**.

Computers need even more rules: Which language? How fast? Who starts? What if something gets lost?

## Who does what?

| Protocol | Job | Remember it by |
| **HTTP** | fetches web pages | the start of an address |
| **HTTPS** | the same, encrypted | **S** for secure |
| **SMTP** | **sends** email | **S**ends **M**ail **T**o **P**eople |
| **IMAP** | reads email, it stays on the server | the same on every device |
| **POP** | downloads email to one device | **pop**s it off the server |
| **FTP** | moves files | **F** for files |

::: Which one?
? a) You pay in a web shop. b) You press *Send*. c) You read your mail on the phone, later on the laptop, and both show the same.
= a) HTTPS b) SMTP c) IMAP
:::

## TCP/IP: a pair

**IP** is the address on the envelope: *where to*. **TCP** makes sure that it arrives: it numbers, waits for an answer, sends again.

::: A conversation
? A: *Packets 1–4 sent.* B: *Got 1, 2, 4.*
= A: *Here's 3 again.*
:::

::: Why don't live videos like to use TCP?
= Waiting for a lost packet would stop the picture. Better a short glitch than a stop. For that there's **UDP**: send it and don't ask
:::

## The shape of the net

!net S=120,90 a=40,40 b=200,40 c=40,140 d=200,140 A=300,40 B=410,40 C=300,140 D=410,140 S-a S-b S-c S-d A-B A-C A-D B-C B-D C-D 450x185 | Left a star: everything goes through the middle. Right a mesh: each one with each other.

::: What breaks?
? a) star: the cable to *a* b) star: the middle c) mesh: the line A–B
= a) only *a* is gone b) everything stands still c) nothing: A–C–B still works
:::

::: How many cables?
? 6 devices: star, and full mesh
mesh: 6 × 5 ÷ 2
= 6 and 15. With 20 devices it'd be 20 and 190. That's why a school is a star and the backbone of the internet a (partial) mesh
:::

## Two addresses for one device

**MAC:** built in, like a serial number. **IP:** given out by the network, like a seat number at the footy: next time you sit somewhere else.

::: Which one changes when you take your laptop to a friend's?
= The IP address
:::

## In layers

Each layer only does **its** job and trusts the one below: the program (HTTP) – the reliability (TCP) – the address (IP) – the cable or the radio. If you change from cable to Wi-Fi, the browser notices nothing at all. That's the whole trick.

## Your own protocol

In twos: sit back to back. You may only knock and tap. Invent a protocol with which you can send a three-digit number: a **start** signal, how to do the digits, how to say **0**, *understood* and *please repeat*. Write down the rules. Then a different pair has to do it by your sheet. Where did they get stuck? That's the place where your protocol has a hole.
