## What happens when the switch is under the coffee?

It’s Monday, 8:40. In room 114 every computer has lost the internet, in room 116 nobody has. With one sentence you can already say a lot: the fault isn’t at the provider and not in the main router. It’s in something that room 114 **shares**. Networks are easier once you ask: *what do they have in common?*

## The devices, by the question they answer

| Device | Its question |
| NIC, network card | How does this computer talk to a cable or to radio waves? |
| switch | Which device in **this** network gets the data? |
| router | Which **network** does it go to next? |
| wireless access point | How do phones get in without a cable? |

A box at home is often all four in one, which is why people use the names as if they meant the same.

## LAN or WAN?

| | LAN | WAN |
| Area | one building or campus | towns, provinces, the world |
| Who owns the lines? | you do | telecom companies, you rent them |
| Example | a high school | a bank with branches from Windsor to Thunder Bay |

The largest WAN is the internet. The web is only one service on it, and email, games and video calls are others.

## Star and mesh

!net S=180,80,Switch A=60,30 B=60,130 C=300,30 D=300,130 S-A S-B S-C S-D 360x160 | A star: each device has its own cable to the middle.

!net A=70,40 B=290,40 C=70,140 D=290,140 A-B A-C A-D B-C B-D C-D 360x180 | A full mesh: everyone is linked to everyone.

| What breaks? | Star | Mesh |
| one cable | one device is cut off | nothing, the data takes another way |
| the device in the middle | **everything** stops | there is no middle |
| cost of cables | low | high: 4 devices need 6 links, 10 devices need 45 |

Many arenas and larger homes use a *partial* mesh of wireless access points: enough links for a detour, but not every link there could be.

## Bandwidth isn’t speed

Bandwidth is how much fits through in a second. **Latency** is how long the first bit is on its way. Think of Highway 401: more lanes mean more cars an hour, but the drive from Kingston to Toronto takes as long as before.

For many remote First Nations communities in Northern Ontario, that difference is felt every day. A signal to a satellite far out, 36 000 km above the Earth, and back down needs about a quarter of a second. Satellites that fly low cut that to a small fraction, and fibre does better still.

::: Which matters more?
? A video lesson that you download the night before. A video call with a nurse.
The download: it may start late, but a lot has to fit through
The call: little data, but every pause is felt
= Bandwidth for the lesson, latency for the call
:::

## Client–server or peer-to-peer

| | Client–server | Peer-to-peer |
| Files are kept | on one server | on everybody’s computers |
| Backups | in one place | each person has to think of it |
| If one machine fails | the server: bad. A client: no problem. | only its own files are missing |
| Suits | a school, a clinic | three friends in a basement |

## Find the fault like a technician

!flow One device or many? ; Cable and lights ; Same switch? ; Router, then provider

Go from **near to far** and change only one thing at a time. If you restart three boxes at once and it works again, you’ll never know which one it was, and next Monday you’ll be standing there again.

## Your school as a network map

Draw your school from what you can see: access points on the ceiling, a printer in the library, a locked closet with blinking lights. Mark the one device whose failure would hurt most people. That is called a *single point of failure*. What would you add so that it isn’t one any more, and who would have to pay for it?
