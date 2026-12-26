## Where should the cable go?

A new hostel in Dehradun has a warden’s office, a library, a common room and forty rooms on two floors. The principal asks you, of all people: “How do we connect all this?” Every question on this page is a part of the answer. In Class XII the board really does put such a plan of buildings in front of you, so this is good training.

## First decision: LAN or WAN?

| | LAN | WAN |
| Area | a house, a school, one campus | towns, countries |
| Whose cables? | your own | leased from a telecom company |
| Example | the hostel | the bank with its 900 branches |

Between the two the Class IX syllabus puts the **MAN**, the network of a town. Below the LAN stands the **PAN**, the watch and the earphones around one person.

The hostel itself is a LAN. Its line to the head office in Delhi makes it part of a WAN.

## Second decision: who is the boss?

In a **client–server** network one strong computer keeps the accounts, files and backups, and the others ask it. In a **peer-to-peer** network all are equal and share directly.

::: Which suits whom?
? (a) Three sisters want to share photos between their laptops. (b) The hostel wants a login for 200 residents and a daily backup.
In (a) a server would cost more than it brings.
In (b) nobody wants to look after 200 computers one by one.
= (a) peer-to-peer, (b) client–server
:::

The price of the second way: when the server is down, nobody can log in.

## Third decision: star or mesh?

!net Switch=180,75 Office=60,25 Library=300,25 Room_1=60,125 Room_2=300,125 Office-Switch Library-Switch Room_1-Switch Room_2-Switch 360x150 | A star: 4 devices need 4 cables

!net A=60,25 B=300,25 C=60,125 D=300,125 A-B A-C A-D B-C B-D C-D 360x150 | A full mesh: 4 devices need 6 links

In a full mesh everybody is linked with everybody. How many links is that for n devices? Each of the n has n − 1 partners, and each link was counted twice: n × (n − 1) ÷ 2.

::: Ten devices
? How many links does a full mesh of 10 devices need, and how many cables does a star need?
Mesh: 10 × 9 ÷ 2 = 45.
Star: one cable for each device.
= 45 against 10
:::

This is why nobody cables a hostel as a full mesh. The internet itself is a **partial mesh**: important points have several links, the rest have one or two. If a digger cuts one, the data takes a different way.

| Failure | Star | Mesh |
| one cable | one device is cut off | hardly noticed |
| the switch | all are cut off | there is none in the middle |

## Fourth decision: which boxes?

- **NIC** (network interface card): it sits in every device and has an address of its own, the MAC address.
- **Switch**: connects the devices of the LAN by cable and sends data only to the right one.
- **Wireless access point (WAP)**: does the same by radio, so that phones can join in.
- **Router**: joins the LAN to the internet.

In a hostel you would put one switch on each floor and one access point for every few rooms, since concrete swallows Wi-Fi.

## Why is it slow at nine in the evening?

The same line, the same devices, and yet it crawls. Four causes are worth knowing.

| Cause | What you can do |
| many users share the bandwidth | book more bandwidth, or limit videos |
| walls, distance, microwave ovens | another access point |
| old transmission medium | copper wire replaced by fibre |
| packets are lost and sent again | look for the bad cable or connector |

::: A fair share
? The hostel has 200 Mbps. At nine o’clock 80 residents are online. How much does each get if it is shared equally?
200 ÷ 80 = 2.5.
A video in HD needs about 5 Mbps.
= 2.5 Mbps: enough for reading and mail, too little for eighty films at once
:::

Do not confuse **bandwidth** with **latency**. Bandwidth is the width of the road. Latency is the time until the first car arrives. For a film the width matters, for a cricket game online the delay does.

## Renting a place on the web

If the hostel wants a website that is reachable day and night, it would need a server that never sleeps. It is simpler to pay for **web hosting**: a company keeps the files on its server. The **ISP**, on the other hand, sells the line to the internet. A host has the shop window, an ISP the road that leads to it. A **DNS server** knows which number belongs to the name.

## What the examiner reads first

- “Star has a central computer.” Say *switch*. A computer in the middle belongs to old books.
- “WAN means wireless.” The W is for *wide*. Wireless LAN is WLAN.
- “The internet is a big LAN.” It is a network of networks, a WAN.

In the Class X paper the words of the web and the protocols carry the marks. Topologies return in Class XII, there with bus and tree.

## Draw it for the principal

Take the plan of your own school and mark every room that needs a connection. Decide where the server stands (dry, cool, locked), where the switches go and which rooms get an access point. Count the metres of cable. Then exchange plans with a friend, and each looks for the point at which one cut would hurt most.
