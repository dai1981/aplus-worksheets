## A plug, a socket, and everyone gets rich

You buy a kettle in Truro, and it fits a socket in Inverness. Nobody thinks about it. Behind it is a **standard**: BS 1363, from 1947. Makers of kettles and electricians have never met.

::: What is the good of standards in networks?
= Devices and programs from **different makers** work together. Without them an Apple laptop could not print on an HP printer by way of a Netgear router
:::

## Protocols, with the question that goes with each

| Question | Protocol |
| How do I ask for a web page? | HTTP |
| … so that nobody can read along? | HTTPS |
| How do I move big files to a server? | FTP |
| How do I *send* an email? | SMTP |
| How do I *read* it and leave it on the server? | IMAP |
| How do I *fetch* it and have it only here? | POP |
| How do I make sure that everything arrives, in the right order? | TCP |
| Where does it have to go? | IP |

::: Say which, and why
? Mr Khan reads his emails on the train on his phone, and answers at the office on his PC. An answer he has read should be marked as read on both.
= IMAP, because the emails stay on the server and all devices see the same state
:::

## Parcel in parcel in parcel

What does the "layers" idea look like when you click on a link?

!draw 450 190 ; r 10 10 430 170 H+K 6 ; r 70 30 350 130 T+K 6 ; r 140 50 262 90 Y+K 6 ; r 220 70 164 50 L+K 6 ; t 40 100 "MAC" 14 ; t 105 100 "IP" 14 ; t 180 100 "TCP" 14 ; t 302 100 "GET /timetable" 14 | Each layer puts its own envelope around what it gets from above

1. **Application**: the browser writes *"Please give me /timetable"* (HTTP).
2. **Transport**: cut into pieces, number them (TCP).
3. **Internet**: put the addresses of sender and receiver on it (IP).
4. **Link**: out through cable or radio, to the next box (Ethernet, Wi-Fi, with the MAC address).

On the other side the envelopes are taken off in reverse order.

::: Which layer?
? a) A packet is missing and is asked for again. b) A router chooses the next step. c) The page is in English. d) Bits turn into flashes of light.
= a) transport b) internet c) application d) link
:::

## Why divide it up at all? (often worth 2 to 3 marks)

- Each layer has **one job**, so it is easier to understand and to test.
- You can **change one** without touching the others.
- Makers can **concentrate** on one layer.
- When there is a problem, you can look for it **layer by layer**.

::: Look for the mistake like a technician
? "The internet doesn’t work." What do you ask, from bottom to top?
= Is the cable in, is the Wi-Fi on? (link) Do I have an IP address? (internet) Do other websites work? (transport) Is it just this one page, or this one browser? (application)
:::

## IP and MAC side by side

| | IPv4 | IPv6 | MAC |
| looks like | 192.168.0.12 | 2001:db8::8a2e:370:7334 | 9C:35:5B:5F:4C:D7 |
| bits | 32 | 128 | 48 |
| written in | denary, 4 numbers from 0 to 255 | hex, 8 groups | hex, 6 pairs |
| given by | the network | the network | the maker |

::: Can this be right?
? a) 192.168.1.300 b) 10.0.0.1 c) 4F:G2:11:09:AA:BC d) 172.16.5
= a) no: a byte ends at 255 b) yes c) no: there is no G in hex d) no: only three parts
:::

::: Why both?
? A packet travels from Bristol to Tokyo.
= The **IP** address of the goal stays the same all the way. The **MAC** addresses change with each hop: they always name the *next* box. Like a train journey: the destination stays Edinburgh, but at each change you look for a new platform
:::

## Wired and wireless: connecting safely

**Ethernet** by cable: steady, fast, hard to tap. **Wi-Fi** on 2.4 GHz (goes further, more crowded) or 5 GHz (faster, shorter). **Bluetooth** for a few metres.

::: Why must Wi-Fi be encrypted more urgently than cable?
= Radio doesn’t stop at your wall. Anybody in the street can receive it. WPA2 or WPA3 makes a jumble of it
:::
