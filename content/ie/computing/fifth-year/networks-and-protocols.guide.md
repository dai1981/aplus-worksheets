## What happens when you press Enter?

You type the address of the national weather service. Less than a second later you see the clouds. In between, a small army has been at work. If you can tell this story in order, you know most of this unit, and the Leaving Certificate likes to ask for it: the *client-server* model and the protocols HTTP, TCP, IP and VoIP are named there.

::: The first second
? Step by step
1. The browser (the **client**) does not know where the server is. It asks **DNS** for the number behind the name.
2. DNS answers with an **IP address**.
3. The browser and the server open a connection with **TCP**: “Can you hear me?” “Yes, and you?” “Yes.”
4. As the address begins with https, they agree on a secret key.
5. The browser sends an **HTTP** request: GET, please, this page.
6. The **server** sends the page back, cut into packets.
7. **IP** carries every packet from router to router. **TCP** puts them in order and asks for lost ones.
8. The browser reads the HTML, finds that ten pictures are missing, and does it all again for them.
= Then you see the clouds.
:::

## Packets or a reserved line?

| | Packet switching | Circuit switching |
| Idea | cut into pieces, each finds its way | one line is reserved from end to end |
| Known from | the internet | the old telephone |
| For | the line is shared, breaks can be got round | steady, in order, no surprises |
| Against | pieces arrive late, mixed up or not at all | the line is blocked even while nobody speaks |

Think of a pause in a phone call. With a reserved line you pay for the silence. With packets, others use it.

Today even phone calls go in packets. That is **VoIP**, voice over IP. It uses UDP and not TCP. Why? If a tenth of a second of your voice is lost, sending it again would only make a gap later on. Better to let it go.

## What is in a packet?

!cells noidx from~ to~ number~ hops~ DATA* DATA* DATA* check~ | A label at the front, the contents, and a check value at the end.

- the **IP address** of sender and receiver
- the **number** of the packet, so that the order can be restored
- a **counter** that goes down at every router. At zero the packet is thrown away. Otherwise lost packets would run in circles for ever.
- a **check value**, with which the receiver finds out whether something was damaged

## The four layers in one line each

| Layer | Question it answers |
| application | What do you want? (HTTP, SMTP, DNS) |
| transport | Has everything arrived? (TCP, UDP) |
| internet | Which way? (IP) |
| link | How do the bits get on to this wire or into this radio wave? |

## Protecting a network

- A **firewall** stands at the gate and checks each packet against rules: which address, which *port*? It does not read your mail for viruses.
- A **proxy** goes shopping for you. The outside sees only the proxy. It can also keep copies of pages that are often asked for, and refuse others.
- **Encryption** makes what is captured worthless.

They answer three different questions: *who gets in*, *who is seen*, *who can read it*. In a good answer you say which question you mean.

## The internet has a body

It is easy to forget that all this is made of glass and metal. More than a dozen cables come ashore in Ireland. Some run to Britain, some straight to America, and one runs from Galway to Iceland. They are as thick as a garden hose. If a trawler tears one, the packets go another way, and you probably notice nothing. In Dublin the networks meet at exchange points, where they hand on each other’s traffic, so that a message from Swords to Tallaght need not go by way of London.

## Speed has two meanings

**Bandwidth:** how much per second. **Latency:** how long until the first bit is there. A ship full of hard disks has an enormous bandwidth and a dreadful latency.

::: Work it out
? A file of 45 MB, a line with 60 Mb per second
45 MB × 8 = 360 Mb
360 ÷ 60 = 6
= 6 seconds, if you have the line to yourself
:::

## Check yourself

1. Which protocol makes sure that nothing is missing, and which chooses the way?
2. Why does a video call not use circuit switching, although that would be steadier?
3. A page loads if you type its IP address, but not with its name. Which service is broken?

*Answers: 1. TCP and IP. 2. It would block a whole line for each call and could not go round a fault. The packets of the internet are good enough. 3. DNS.*
