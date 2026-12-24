## A clinic with wings

The Royal Flying Doctor lands on a red dirt strip. In the plane the nurse takes an X-ray of a stockman's leg. Ten minutes later a specialist in Adelaide is looking at it. What was in between?

| Section | Kind of network |
| the X-ray machine and the laptop in the clinic | **LAN**: small, one place |
| clinic → satellite → ground station → hospital | **WAN**: hundreds of kilometres |
| the hospital's 800 computers | **LAN** again |

::: LAN or WAN?
? a) all the computers in your school b) a supermarket chain's tills all over Australia
= a) LAN b) WAN
:::

## Switch, router, access point

- **Switch:** joins devices in **one** network, by cable. It knows who's sitting at which socket.
- **Wireless access point:** the same without a cable.
- **Router:** joins **different** networks. It's the gate to the outside.

::: Which device?
? a) The office computer sends something to the printer in the next room. b) The office computer opens a page in Japan.
= a) the switch is enough b) the switch, and then the router
:::

The little box at home is all three in one. That's why everybody calls it *the router*.

!net PC=50,50 Tablet=50,150 Box=170,100 Net=290,100 Server=400,100 PC-Box Tablet~Box Box-Net Net-Server 450x200 | A cable to the PC, radio to the tablet, and behind the box the big wide world.

## Every packet has a label

*From: 192.168.1.20 · To: 203.0.113.8 · Packet 7 of 412 · Load: a piece of the leg*

::: What happens if packet 7 doesn't arrive?
= The other side asks for it again. A leg with a hole in it is no good to a doctor
:::

::: And with a phone call?
= There it's just left out. Asking again would take longer than the word
:::

## Name into number

**DNS** turns *hospital.example* into *203.0.113.8*. If DNS is down, it looks as if the internet's broken. In fact only the phone book is missing.

## The internet or the web?

The X-ray travels over the **internet**. No web page is needed for it. The **web** is one service among many: email, video calls, games, payments, X-rays.

## How long does it take?

Radio waves are as fast as light. But a satellite above the equator is about **36,000 km** up. Up, down, answer up, answer down: about half a second. Newer satellites fly far lower, so they answer faster; but you need thousands of them.

::: What's that good for?
? For which of these is half a second bad? a) sending an X-ray b) operating with a remote-controlled robot
= b. For a it doesn't matter
:::

## Who listens in?

A packet passes many stations. So that no one reads along, it's **encrypted** before it sets off. You can see this by *https* in the address.

## Draw your network

Sketch everything at home that's connected: devices, cables (a solid line), radio (dashed), and the way out. Then ask two people from different places (a city flat, a farm, a caravan) how the internet gets to **them**. What would the flying doctor need at each of these places?
