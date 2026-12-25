## A parcel to Tokelau

There is no airport on Tokelau. A parcel goes by van, then by plane to Samoa, then by ship for a day or more. The writer has no idea about ships. The captain has no idea what is in the parcel. Each does one job, and **it still arrives**. The internet is built like that.

## Wrapping up

| Layer | Adds | Thinks about |
| application | the message itself | what do I want? |
| transport | numbers, port | is it all there, and in order? |
| internet | IP addresses | which way through the world? |
| link | MAC addresses | how to the next box? |

On the way down each layer packs another envelope round it. At the other end they are taken off in the opposite order. This is called **encapsulation**.

::: How much is wrapping?
? 1460 bytes of content, 20 bytes from TCP, 20 from IP, 18 from Ethernet. What share is content?
= 1460 ÷ 1518 is about 96%
? And a chat message of 20 bytes?
= 20 ÷ 78 is about 26%. Three quarters is envelope
:::

## Why layers at all?

- You can **change** one without touching the others: cable today, Wi-Fi tomorrow.
- Different companies can build different parts, and they fit, because the **standard** says what goes in and what comes out.
- You can look for faults layer by layer.

::: Which layer is ill?
? *The plug is out. / The page opens by number but not by name. / The mail program says "wrong password".*
= Link. Application (DNS belongs up there). Application
:::

## IP address and MAC address

| | IP | MAC |
| like | your address | your fingerprint |
| given by | the network you are in | the maker of the network card |
| changes when you move? | yes | normally not |
| example | 192.0.2.44 | 3C:22:FB:0A:91:5E |

::: From home to the library
? You take your laptop to the library. Which one changes?
= The IP address. (Many phones now make up a new MAC address for each network, on purpose, so that shops cannot follow them. So even the fingerprint is not certain any more.)
? A MAC address has 48 bits. How many hex digits is that?
= 48 ÷ 4 = 12
:::

IPv4 has 32 bits, about 4.3 thousand million addresses. There are more people than that. **IPv6** has 128 bits, enough for every grain of sand.

## Know who does what

| Protocol | Job |
| HTTP / HTTPS | pages / pages, encrypted |
| FTP | files |
| SMTP | sends mail |
| POP / IMAP | fetches mail / leaves it on the server |
| TCP | splits, numbers, repeats |
| UDP | just sends |
| IP | addresses and ways |
| Ethernet, Wi-Fi | across one cable, through one room |

::: One click, many protocols
? You open https://www.example.org at the library. Put in order: *TCP, DNS, HTTPS, Wi-Fi.*
= DNS asks for the number. TCP opens a connection to it. HTTPS agrees on a key and fetches the page. And Wi-Fi carries every single packet of it
:::

## How two strangers begin

TCP starts with three knocks:

!flow Are you there? ; Yes, and you? ; Yes. Let us begin | SYN, SYN-ACK, ACK

::: The cost of being polite
? The way to a server in London and back takes 0.27 seconds. How long do you wait at least before the first word of content?
= One round for the greeting and one for the question: about 0.54 seconds, and more with encryption. This is why big pages keep copies in Auckland or Sydney
:::

## Standards are made by people

Whoever writes the rules decides who fits in. For a long time, names in web addresses could have only the letters a to z. Since 2010, macrons have been allowed in .nz names. A standard is never just technology.

## At home

Type *tracert* (Windows) or *traceroute* (Mac) and the name of a page into the console. You see each router on the way, with the time. Where does the number jump? That is most likely the sea.

## Try it yourself

1. Play it with envelopes: four people, four layers, one message, and four more on the other side. What happens if somebody opens an envelope that is not for them?
2. Explain to somebody why a mail program needs **two** protocols.
