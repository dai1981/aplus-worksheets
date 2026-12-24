## A present from Broome to Hobart

You wrap a present and write *Happy birthday, Nan!* on it. Mum packs it into a carton. The post office sticks an address and a tracking number on it. The pilot sees neither Nan nor the present, only a container with a destination. Each one does **their** job and doesn't look into the box. In Hobart everything's unpacked in the opposite order.

| Layer | Its question | Example | In the picture |
| **application** | What do the programs say? | HTTP, SMTP, IMAP | the card |
| **transport** | Has everything arrived? | TCP, UDP | the tracking number |
| **internet** | Which way there? | IP | the address |
| **link** | How across the next bit? | Ethernet, Wi-Fi | the plane, the ute |

!flow HTTP ; + TCP ; + IP ; + Ethernet | On the way down each layer packs something round it. On the way up it's unpacked.

::: Which layer?
? a) the plug doesn't click in b) *404 not found* c) packet 7 is requested again d) the router picks a route
= a) link b) application c) transport d) internet
:::

::: The school changes from cable to Wi-Fi. What has to be changed in the browser?
= nothing. Only the bottom layer's different. That's the whole reason for layers
:::

## Why standards?

In 1901 the Australian states had three different railway gauges. At Albury everybody had to change trains in the night, with all their luggage, until 1962. Networks without a standard would be just like that: each company's phone only talking to its own.

::: Protocol or standard?
= A **protocol** is a set of rules for a conversation. A **standard** is an agreement that everybody keeps to it (for hardware as well: plugs, voltages)
:::

## Two addresses

| | IP | MAC |
| like | where you're staying just now | your fingerprint |
| given by | the network | the maker |
| changes? | yes | normally no |
| used for | the whole journey | the next hop |

::: What do they look like?
? a) 192.168.1.20 b) 3C:22:FB:10:9A:04 c) 2001:db8::7
= a) IPv4 b) MAC c) IPv6
:::

::: Why is there IPv6?
IPv4 has 32 bits: about 4.3 billion addresses
= That's less than one for each person. IPv6 has 128 bits
:::

::: Is 192.168.1.300 possible?
= No: each part's one byte, 0 to 255
:::

## The handshake

!flow A: Hello? ; B: Hello! Can you hear me? ; A: Yes. ; data | TCP first makes sure that both are there.

Then: each packet has a number, each one's confirmed, and what's missing is sent again. **UDP** does nothing of all that and is therefore quicker: for games, live video, video calls.

## Names instead of numbers

You type *abc.net.au*, but IP wants numbers. In between there's **DNS**, a phone book spread over the whole world.

::: *ping 8.8.8.8* works, *abc.net.au* doesn't. What's broken?
= DNS. The way's all right, just the phone book doesn't answer
:::

## Email needs two or three

**SMTP** sends (also from server to server). **IMAP** leaves it on the server: the same on every device. **POP** fetches it onto one device.

::: On the phone it's gone since you opened the mail on the laptop. Which one's set?
= POP. Change it to IMAP
:::

## From the inside to the outside

Take a real message (max. 20 characters). Cut it into three packets. Put each into an envelope (transport: *2 of 3*), this one into a bigger one (internet: from, to), this one into a third one (link: next desk). Four people are routers and may only read the **outermost** envelope, and have to swap it for a new one at each hop. Let one packet "disappear". Who notices it, and on which layer?
