## The five-mark plan

One question returns almost every year: an organisation has four blocks, a table gives the distances, another the number of computers. You are the network engineer. Where does the server go? Which cable layout? Where do you put a repeater, where a switch? This page prepares you for it.

## Devices, by the question they answer

| Device | Its question |
| Ethernet card (NIC) | How does this computer get on to the network? Has a MAC address |
| RJ45 | Which plug? Eight contacts, at the end of the twisted pair |
| Wi-Fi card | How does it get on without a cable? |
| Modem | How do digital data get over an analogue line? |
| Repeater | How does a weak signal go further? |
| Hub | How do I connect several? It shouts to all |
| Switch | The same, but it delivers only to the right one |
| Router | Which way to another network? Works with IP addresses |
| Gateway | How do networks with *different* protocols understand each other? |

::: Three that sound alike
? Which one is it? (a) sends each frame only to the port of the receiver, (b) joins the LAN of the school with the internet, (c) translates between two networks that speak differently.
(a) knows the MAC addresses at its ports. (b) chooses routes. (c) is an interpreter.
= (a) switch, (b) router, (c) gateway
:::

## How far does it reach?

PAN: within some ten metres, around one person. LAN: a room, a building, a campus. MAN: a city, such as cable television or the offices of a municipality. WAN: countries and continents; the internet is the largest.

The question in the paper is usually “Which type of network is formed between the blocks?” If all of them stand on one campus and the distances are in metres, the answer is LAN. With the head office in another state: WAN.

## Topologies and their cable bills

!net PC1=50,40 PC2=50,120 PC3=230,40 PC4=230,120 Switch=140,80 PC1-Switch PC2-Switch PC3-Switch PC4-Switch 280x160 | Star: one cable for each computer

| | Bus | Star |
| Cable | little | much |
| One cable breaks | a break in the backbone stops all | only one PC is out |
| Finding the fault | hard | easy |
| Growing | up to the length of the bus | plug in another one |

The heart of the star is its weak point: if the switch dies, everything is silent. A **tree** is a bus or star of stars, as in a school with a switch on each floor and a main switch below. It grows very well, and if a cable breaks, one branch is out.

## A worked plan

Kaveri Institute in Mysuru has four blocks.

| From | To | Distance |
| Admin | Library | 40 m |
| Admin | Labs | 60 m |
| Admin | Hostel | 170 m |
| Library | Labs | 80 m |
| Library | Hostel | 150 m |
| Labs | Hostel | 120 m |

Computers: Admin 25, Library 15, Labs 110, Hostel 20.

::: 1. Where should the server stand?
? Give a block and a reason.
Most of the traffic should stay in the house. The house with the most computers has the most traffic.
= in the Labs, with 110 computers
:::

::: 2. Which layout needs little cable?
? Suggest connections between the blocks.
Star around the Labs: 60 + 80 + 120 = 260 m.
Shortest links first: Admin–Library 40, Admin–Labs 60, Labs–Hostel 120, together 220 m.
= the second one is shorter by 40 m; the star is easier to maintain. Draw one and say why
:::

::: 3. Repeater and switch
? Where is each needed?
Twisted pair carries about 100 m. Only Labs–Hostel (120 m) is longer.
In every block several computers have to be connected.
= a repeater between Labs and Hostel; a switch in every block
:::

If the cable is optical fibre, 120 m are nothing, and the repeater is unnecessary. Say so in your answer; it shows that you think.

::: 4. The link to the head office in Shillong
? Which medium and which device?
Mountains and 2000 km do not invite one to lay a private cable.
= satellite or a leased line of a telecom company; a router at each end
:::

Other favourite parts: a **firewall** against intruders, **VoIP** for free calls between the blocks, **web hosting** for the site.

## Hub or switch: do the sum

Twenty computers hang on a hub, and one sends 5 MB to its neighbour. The hub sends the data to all other nineteen: 95 MB run through the cables, 90 of them for nothing. The switch: 5 MB. For this reason hubs hardly exist in shops any more. In the syllabus they live on.

## Corrections

- “A modem connects two LANs.” → That is the task of a router.
- “A repeater filters data.” → It only refreshes the signal, faults included.
- “In a star the computers are connected with one another.” → each only with the middle.
- “A switch and a router are the same.” → A switch works *within* a network, a router *between* networks.

## Survey your own campus

Pace out the distances between the blocks of your school (measure your step first) and count the computers. Make the two tables as in the examination. Then ask the lab assistant how it is really wired and compare. Perhaps you find a repeater where you had planned one; perhaps you find a cable that hangs over a mango tree and is not in any textbook.
