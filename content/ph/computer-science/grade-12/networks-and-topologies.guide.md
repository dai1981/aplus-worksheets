## Draw it first

In the course, *network mapping* comes before the first cable. So take paper. Where are the walls, the outlets, the door? Where does the fiber line come in? Who needs a cable, who needs Wi-Fi? An hour with a pencil saves a day on a ladder.

## Small and large

| | LAN | WAN |
| where | a shop, a school, a home | cities, islands, countries |
| who owns the lines | you | mostly a provider |
| example | the computer laboratory | all branches of a bank |

The internet is the largest WAN of all: a network of networks. Between our islands, much of its data runs through cables on the sea floor.

## Who does what

| Device | Remember it as |
| switch | the mailman inside the house: he knows every door |
| router | the gate to other networks |
| access point | a switch without cables, for Wi-Fi |
| repeater | says everything again, louder, but slower |
| modem or fiber box | translates for the provider’s line |

The white box in your living room is usually three of these in one case. In a laboratory they are separate, so that you can place and replace them one by one.

A **managed** switch can be configured: which port belongs to the office, which one to the learners. An **unmanaged** one just works, and that is all it does.

## Star and mesh

!net S=180,90,Switch A=60,40,PC_1 B=60,140,PC_2 C=300,40,PC_3 D=300,140,Printer S-A S-B S-C S-D 360x190 | A star. If the cable of PC 1 breaks, only PC 1 is out. If the switch breaks, everybody is out.

In a **full mesh**, everyone is connected with everyone. Each new device needs a link to all the old ones, so it becomes expensive quickly.

::: How many cables?
? 6 devices. Star or full mesh?
star: one cable for each device, 6
mesh: 6 × 5 ÷ 2 = 15
= 6 against 15; with 20 devices it is 20 against 190
:::

A **partial mesh** is the compromise: only the important points have a second way. Many homes know it as “mesh Wi-Fi”.

Your textbook may also show **bus** and **ring**. You will hardly install them today. They are good for exam questions and for old buildings.

## Peer-to-peer or client–server?

Three computers in a small shop can simply share a folder. That is **peer-to-peer**: cheap, and nobody is responsible. With forty computers it becomes a nightmare. Forty times the same password change, forty times a forgotten backup. Then you want a **server** with accounts, shared folders and rules in one place.

## “Sir, ang bagal ng internet!”

1. Slow for **one** person? Look at that device and its cable.
2. Slow only on **Wi-Fi**? Distance, concrete walls, too many devices, the neighbor on the same channel.
3. Slow for **everybody**? Somebody is downloading, or it is the line itself. Test with a cable directly at the router.

This splitting of the problem is worth more than any tool.

## Plan for a small internet café

Ten PCs, one printer, one counter, Wi-Fi for customers. Draw the map. Count cables, ports and meters. How big must the switch be if next year two more PCs come? Should the Wi-Fi of the customers see the PC at the counter? (No. Find out what a *guest network* is.) Then estimate the costs. In Quarter 4, a business proposal is part of the course. You have just begun it.
