## Follow one click

You type *https://news.example.com* and press Enter. In about half a second this happens:

1. **DNS:** "Which IP address has news.example.com?" – "203.0.113.7."
2. **TCP:** your computer knocks at that address. *"May I?" – "Yes, may I, too?" – "Yes."* This is the **three-way handshake**.
3. **TLS:** both agree on a secret key. From here on all is encrypted.
4. **HTTP:** "GET / please." – "200 OK, here is the page."
5. The page mentions 40 pictures: 40 more questions.

Nearly every protocol of this unit has already appeared. A page is not *sent* to you. You *fetch* it, piece by piece.

## Four layers and an envelope in an envelope

| Layer | Adds | Protocols | Device |
| application | the message itself | HTTP, HTTPS, FTP, SMTP, IMAP, POP | |
| transport | numbers, ports | TCP, UDP | |
| internet | IP addresses | IP | router |
| link | MAC addresses | Ethernet, Wi-Fi | switch, NIC |

!cells Link! IP TCP* HTTP_data noidx | On the way down each layer puts its own envelope around the last one. The receiver opens them in the opposite order.

::: On which layer?
? (a) A packet is lost and is asked for again. (b) A plug is loose. (c) The router chooses the next way. (d) The browser asks for a picture.
= (a) transport (b) link (c) internet (d) application
:::

**Why bother with layers?**

1. Each one can be changed without touching the others.
2. Different companies can build different parts, and they still fit.
3. In case of a fault you can check layer by layer.

## IP and MAC: both are needed

A letter to Tokyo carries the final address all the way. But each postal worker only wants to know, "Who gets it from me *next*?"

- The **IP address** (goal) stays the same during the whole journey.
- The **MAC address** changes with each hop: always the next device.

| | IP address | MAC address |
| given by | the network | the maker |
| changes? | yes, in another network | normally not |
| looks like | 192.168.0.14 | 3C:52:82:1F:A0:07 |
| length | 32 bits (IPv4) | 48 bits |

::: Are there enough addresses?
? IPv4 has 32 bits. How many addresses? There are about 8 billion people.
2^32 = 4,294,967,296
= Only 4.3 billion: not even one for each person. That is why there is IPv6 with 128 bits. That is enough for every grain of sand on the earth.
:::

*Until then a trick helps:* your router has *one* public address, and inside all devices have private ones (192.168…). The router remembers who asked for what.

## TCP or UDP?

| | TCP | UDP |
| arrives completely? | guaranteed | perhaps |
| right order? | yes | perhaps not |
| overhead | more | hardly any |
| for | web, email, files | calls, live video, games |

::: Why not repeat in a phone call?
? A tenth of a second of speech has been lost. Why does the program *not* ask for it again?
It would arrive when the sentence is long over.
= Too late is as bad as never. Better a short crackle than a pause.
:::

## Email needs three protocols

!flow Mia's laptop ; Mia's server ; Leo's server ; Leo's phone | SMTP, SMTP, and then IMAP or POP.

- SMTP **pushes**, IMAP and POP **pull**.
- **IMAP:** the original stays on the server. If you read it on the phone, it is also marked as read on the laptop.
- **POP:** the mail comes to one device and mostly disappears from the server. If the device breaks, the mail is gone.

## Ports: doors in one house

A server has *one* address but many services. The port number says which door: 80 for HTTP, 443 for HTTPS, 25 for SMTP. So one computer can offer web and email at the same time. A firewall can lock single doors.

## Packet switching

::: How many packets?
? A picture has 300,000 bytes. A packet carries at most 1,460 bytes of it.
300,000 ÷ 1,460 is about 205.5
= 206 packets. The last one is not full.
:::

In old telephone networks a line was reserved for the whole conversation, even when both were silent (*circuit switching*). In packet switching the packets of thousands of people share the same cable. This is why the internet can be so cheap.

And each packet has a counter, the *time to live*. With every router it goes down by 1. At 0 it is thrown away. Otherwise lost packets would go around in circles forever.

## Standards: why a Korean phone understands an American router

A standard is an agreement that everybody can read and follow. Without them you would need the network, the phone, and the browser from the same company. The rules of the internet are published for free, as *RFCs*. The first one is from 1969.

::: What is an advantage for the customer?
? Give two.
= You can combine devices of different brands. And because the makers compete, prices go down.
:::

**See it with your own eyes:** open a command line and type *ping example.com* (how long does it take there and back?) and *tracert example.com* (on a Mac: *traceroute*). You will see a list of routers. In how many hops do you reach a server on another continent? Mostly it is fewer than 20!
