## The stack, and what gets added at each floor

A message of 4,000 bytes sets off. Follow it down.

| Layer | What it does | What it adds |
| application | says *what* is wanted (HTTP, SMTP …) | the request |
| transport | splits into segments; numbers them; **port numbers** | port 443, sequence number |
| internet | **IP addresses** of source and destination | makes *packets* of it |
| link | **MAC addresses** for the next hop | makes *frames* of it |

::: What for are ports?
? One computer, one IP address. Mail, browser and a game are all receiving at once.
= IP brings the packet to the *house*, the port to the right *flat*. Web servers listen at 80 (HTTP) or 443 (HTTPS)
:::

A **socket** is IP address plus port, for example 192.0.2.7:443.

## What stands in a packet?

- **Header**: addresses, sequence number, protocol, **time to live** (hop limit)
- **Payload**: the data
- **Trailer**: a checksum

::: What would happen without a hop limit?
= A packet that had lost its way would go round in circles for ever. Each router takes 1 off; at 0 it is thrown away
:::

## Packet or circuit switching?

| | Packet | Circuit |
| path | each packet its own | one, reserved from start to end |
| order | mixed; is sorted at the goal | kept |
| if a link fails | goes round it | broken off |
| pauses | others can use the line | the line is blocked all the same |
| delay | varies (*jitter*) | constant |

::: Explain, 4 marks: why is the internet packet-switched?
= Many share the same lines, so capacity isn’t wasted in the pauses. There is no single point of failure, as packets can take other routes. Only what is lost has to be sent again. (Price: overheads through headers, and delays through sorting)
:::

## DNS as a chain of questions

!flow resolver ; root_server ; .uk_server ; bbc.co.uk server | "Who knows .uk?" – "Who knows bbc.co.uk?" – "What address has www?"

::: Why does it hardly ever take so long?
= **Caching**: browser, computer and provider remember answers for a while
:::

::: And why isn’t there simply *one* big list?
= Single point of failure; millions of queries a second; every change by one single office. The hierarchy shares out both the work and the responsibility
:::

## Hardware: which layer do you live on?

- **Hub** (old): shouts everything to everyone.
- **Switch**: reads MAC addresses. Link layer.
- **Router**: reads IP addresses. Internet layer.
- **Gateway**: joins networks with *different protocols*, repacks.

## Wi-Fi: talking without interrupting

Everybody shares one room of radio. **CSMA/CA**: *listen → is it free? → wait a random moment → send → wait for confirmation*.

::: Why a random time?
= If two were waiting for the end of a third, and both began at once, they would collide each time
:::

**Hidden node**: A and C can each hear the access point B, but not one another. Both think it is free. The cure: *RTS/CTS*. A asks, "May I?", and B’s "Yes, A!" is heard by C as well.

## Firewall, proxy, encryption: say precisely who does what

- **Packet filtering**: checks each packet’s addresses and ports against a list.
- **Stateful inspection**: also remembers which conversations are going on, so an "answer" to which nobody has asked the question is not let in.
- **Proxy**: stands in between and asks *in your place*. The outside world sees its address, not yours. It can keep a **cache**, filter and log.

::: Which one would you use?
? A school wants to a) speed up a page that 30 pupils call up at the same time b) keep requests from outside to port 23 away c) hide the pupils’ addresses.
= a) proxy with a cache b) packet filter c) proxy
:::

## Client–server or peer-to-peer, once again

::: A new light
? Why do big games send updates of 60 GB partly by peer-to-peer?
= Each player who already has a part passes it on. The more want it, the more givers there are. With client–server it is just the other way round: the more, the slower
:::

::: Calculate
? 4,000 bytes, at most 1,460 bytes of data per packet, 40 bytes of header each.
4,000 ÷ 1,460 is about 2.7, so 3 packets
3 × 40 = 120
120 ÷ 4,120 is about 0.029
= 3 packets, about 3% overhead. With tiny messages of 20 bytes it would be two thirds
:::
