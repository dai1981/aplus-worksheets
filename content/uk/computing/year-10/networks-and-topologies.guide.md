## Three islands and a school bus: LAN or WAN?

A small island school has one building with 12 computers, all joined with its own cables: a **LAN**. The council links its schools on several islands and the mainland: a **WAN**. It hasn’t laid those cables under the sea itself, but *hires* the line.

::: The two criteria
? What do you have to mention for full marks?
= **Area** (one site / far apart) and **who owns the connections** (yourself / hired from a telecoms firm)
:::

## Client–server or peer-to-peer?

| | Client–server | Peer-to-peer |
| files | in the centre | on each device |
| backup | once, in the centre | everyone for themselves |
| accounts | in the centre; log in anywhere | on each device separately |
| cost | server and somebody who knows about it | cheap, quick to set up |
| if it breaks down | server gone: all stop | one gone: the others go on |

::: Give advice
? a) A family with two laptops and a printer. b) A college with 1,200 students. c) Four friends at a gaming night.
= a) and c) peer-to-peer b) client–server
:::

## The hardware, in the order in which a packet meets it

!flow NIC ; wireless access_point ; switch ; router | From your laptop out into the world

- **NIC**: the part *in* the device which joins it to the network. It has the MAC address.
- **WAP**: turns radio into cable and back.
- **Switch**: knows which device hangs on which socket, and passes on a frame *only* there.
- **Router**: joins *networks* to each other, and picks the way by the IP address.

::: Switch or router?
? a) sends a document from the PC to the printer in the same room b) sends a question to a server in Dublin
= a) switch b) router. The box you have at home is router, switch and access point in one, which is why people mix them up
:::

## Star and mesh: more than advantages

!net S=110,90,Switch A=40,30 B=180,30 C=40,150 D=180,150 M=300,30 N=410,50 O=390,150 L=290,130 S-A S-B S-C S-D M-N N-O O-L L-M M-O 450x180 | Left a star, right a partial mesh

::: Follow a message in the right-hand picture
? The line from M to N is broken. How does M reach N?
= M → O → N
:::

::: Exam question, 2 marks
? *Explain one reason why a hospital might choose a mesh.*
= There are several routes between devices, **so** if one connection fails, data can take another and the network goes on working, which matters when lives depend on it
:::

**Full** mesh: everyone with everyone. **Partial** mesh: only some. A full mesh of 20 devices would need 190 cables, which is why hardly anybody does it with wires.

## Why is it slow?

1. **Bandwidth** of the connection
2. **Number of users**, and what they are doing (a film weighs more than an email)
3. **Transmission media**: fibre, copper, radio
4. **Interference**, walls, distance (Wi-Fi)
5. **Errors**: lost packets have to be sent again

::: How much is left for each?
? 300 megabits per second, 60 pupils are watching a video of 4 megabits per second.
60 × 4 = 240
300 ÷ 4 = 75
= It is enough, and up to 75 pupils could watch
:::

::: Wi-Fi or cable?
? Name one advantage of each, for a library.
= Wi-Fi: visitors can use their own devices, wherever they sit. Cable: steady speed for the desk computers, no interference, harder to listen in
:::

## Four things about the internet

- The **internet** is the network of networks: cables, routers. The **World Wide Web** is one *service* on it.
- **DNS** turns a name into an IP address. *Browser asks DNS server → if it doesn’t know, it asks another → IP comes back → browser calls the web server.*
- **Hosting**: your pages lie on somebody’s server, which is on day and night.
- **Cloud**: storage, programs and computing power over the net.

::: The cloud: two for, two against
= For: can be reached from anywhere; you buy no servers of your own, and grow when you need to. Against: without internet you are stuck; you have to trust the provider with your data
:::
