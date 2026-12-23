## Two cups and a string

If you join two cups with a string, you can talk through it. That is the smallest **network**: two people and a link. Join computers, and you have a computer network.

**Why do we do that?** To share one printer among many, to send messages, to play together, and to open a file here that you saved over there.

## Small and large

!net A=50,40,Tablet B=50,100,Laptop C=50,160,Printer S=160,100,@Switch R=250,100,@Router W=330,100,!Internet A-S B-S C-S S-R R-W 380x195 | On the left the network of a school. The router is the door to the rest of the world.

| | **LAN** (local) | **WAN** (wide) |
| Where? | one house, one school | cities, countries |
| Who owns it? | you or the school | many companies together |
| Biggest example | | the **internet** |

- A **switch** connects the devices *inside* the building.
- A **router** connects your network *with others*. It is the gatekeeper.
- **Wi-Fi** is only another kind of wire: radio waves instead of a cable. Wi-Fi is *not* the internet! You can have full bars of Wi-Fi and still no internet, if the cable outside the house is broken.

::: Which device?
? (a) Joins the 30 computers in one lab. (b) Sends your email out of the school. (c) Joins your phone without a cable.
= (a) switch; (b) router; (c) wireless access point (Wi-Fi)
:::

## Every device needs an address

A letter without an address never arrives. In a network the address is a number, the **IP address**, for example 192.168.0.14. It tells the routers where to go.

## Why cut a picture into packets?

Imagine a freight train with 1,000 cars on a road with only one lane. Nobody else gets through! With 1,000 small cars there is room for everybody in between.

Each **packet** is like a small envelope:

| On the envelope | In the envelope |
| To: 203.0.113.9 | a small piece of your picture |
| From: 192.168.0.14 | |
| Packet 7 of 20 | |

::: Follow the packets
? Your message "HELLO MOM" goes in packets of three characters. Packets: 1 HEL, 2 LO␣, 3 MOM. They arrive as 3, 1, 2. What must the other computer do?
Look at the numbers.
= Put them in order: 1, 2, 3. Then the message is right again.
:::

::: One is missing
? 200 packets are on their way. Number 57 gets lost. How many must be sent again?
= Only 1. If the picture had traveled in one piece, all of it would have to be sent again.
:::

**Different ways:** each router chooses the best way *at this moment*. If there is a traffic jam or a cable is broken, the next packet goes around it.

## Two kinds of speed

- **Bandwidth:** how *much* can go through at once? A wide pipe or a thin one.
- **Latency:** how *long* does the first drop need?

A video needs a wide pipe. For a racing game a short time matters more: if the brake arrives half a second late, you are already in the wall.

::: How long does it take?
? A file has 60 megabits. The connection does 20 megabits per second. How long?
60 ÷ 20 = 3
= 3 seconds. If three people share the line, it takes about 9.
:::

## Client and server

Your tablet *asks*: it is the **client**. The computer that *answers* is the **server**. In a restaurant you are the guest, and the person who brings the soup serves you. One server can have thousands of guests at once. When there are too many, it becomes slow, or it "goes down."

## Repair service

The page does not open. Go through it from near to far:

1. Is Wi-Fi switched on? Airplane mode off?
2. Does *another* page open? Then only this one server is down.
3. Does it work on another device? Then the trouble is in *your* device.
4. Nothing works at all? Restart the router.

Do you see the trick? With each question you cut away half of the possible reasons.

**Build it:** Play "internet" in class. Six children are routers, two are computers. Send a cut-up poem across the room. One router may close now and then. Does the poem arrive?
