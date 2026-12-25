## Two radios on a mountain

On a tramp, two people talk by radio. They have rules. *Over* means: now you. *Say again* means: I did not get that. *Out* means: finished. If both talk at once, nobody hears a thing. These rules are a **protocol**. It does not matter which radio you bought. It matters that both of you know the rules.

## Layers: everyone does one job

| Layer | Question | Protocols |
| application | what is it about? | HTTPS, SMTP, IMAP |
| transport | has all of it arrived, in order? | TCP |
| internet | which way? | IP |
| link | how does it get across this one cable? | Ethernet, Wi-Fi |

::: You change from cable to Wi-Fi
? Which layer changes? What does the web page notice?
= Only the bottom one. The page notices nothing. That is the point of layers
:::

## Three mail protocols

- **SMTP**: *Send* Mail To People (that is not what the letters stand for, but it helps).
- **POP**: takes the mail down to one device.
- **IMAP**: leaves it on the server, and every device sees the same.

::: Follow one e-mail
? Lucy writes from her laptop to Grandad, who reads it on his phone. Which protocols are used?
= Laptop to her mail server: SMTP. Her server to his: SMTP again. His server to the phone: IMAP
:::

## Shapes of networks

!net S=90,90,Switch A=30,30 B=150,30 C=30,150 D=150,150 S-A S-B S-C S-D P=280,30 Q=400,30 R=280,150 T=400,150 P-Q P-R P-T Q-R Q-T R-T 440x180 | On the left a star, on the right a full mesh

| | Star | Mesh |
| one cable breaks | one device is off | nothing happens |
| the middle breaks | everything stops | there is no middle |
| cables for 5 devices | 5 | 10 |

::: Count the cables
? A full mesh of 8 devices. How many cables?
= Each of the 8 goes to 7 others: 56. But each cable has been counted from both ends: 28
? And with 50 devices?
= 50 × 49 ÷ 2 = 1225. This is why nobody wires an office that way
:::

After an earthquake, small radio nodes that form a **mesh** are useful. Each passes on messages for its neighbours. When one falls over, the others find another way.

## TCP or UDP?

**TCP** asks after every lost packet. **UDP** just throws and does not look back.

::: Which one fits?
? *A bank transfer. A live rugby match. A game where you see where the others are. A photo for a school report.*
= TCP. UDP. UDP: the position from half a second ago is useless anyway. TCP
:::

## HTTP or HTTPS?

You sit in a café with free Wi-Fi. With **HTTP**, somebody at the next table can read along. With **HTTPS** they see only that you talk to a certain server, but not what about.

::: Three habits in the café
? What do you do before you type a password there?
= Look for https. Check that the name of the network is really the café's (ask at the counter). Or use your phone's own data instead
:::

## Error or silence?

Networks have a small tool called *ping*: "Are you there?" Two computers are at work, and only the answer counts.

::: Read the signs
? The router answers. A server on the internet does not. What do you know?
= The way to the router is fine, so your cable and your Wi-Fi are fine. The trouble lies after it. Or the server simply does not answer pings
:::

## At home

Next time the internet is "down", test from near to far. Does the printer work? Does the router's own page open? Does a second device have the same trouble? Then you can tell the helpdesk in one sentence what is broken, and they will love you for it.

## Try it yourself

Invent a protocol for two people who may only knock on a table. You need: start, letters, end, "say again". Try it with a friend, and change it until a word gets through without a mistake. Write down which rule was missing at first.
