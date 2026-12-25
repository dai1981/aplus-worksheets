## What a network is for

Two computers that share one printer are already a network. The reasons are always the same: share devices, share files, talk to each other, and look after many computers from one place. The price is also the same: if something central breaks, many people stand still, and a virus can travel.

## How far does it reach?

| | LAN | WAN |
| Area | one flat, one school | a country, the world |
| Lines | mostly your own | rented from a provider |
| Example | the computer lab | branches of a bank in Jurong and Tampines |

The internet is the biggest WAN. The World Wide Web is not the internet. It is one of the services that run *on* it, like e-mail or video calls. The network is the road, the web is the traffic to one kind of shop.

## With or without a cable

- **Wired**: steady, fast, hard to tap from outside. But somebody has to lay the cables.
- **Wireless**: you can move, and guests join easily. But walls weaken the signal, neighbours disturb it, and strangers nearby can receive it. That is why Wi-Fi must be encrypted.

A good answer chooses by the place. For an exam server take a cable, for a café take Wi-Fi.

## Who is in charge?

**Client-server:** one strong computer, the server, stores the files and checks the passwords. The clients ask, it answers. Schools and banks use it: one place for backups, one place for access rights. If the server is down, nobody can work.

**Peer-to-peer (P2P):** all computers are equal and share directly. It is cheap and quick to set up at home. But every owner must take care of security and backups alone, and a file is missing when its owner goes home.

::: Which one fits?
? A clinic has 25 computers with patients’ records.
the records are sensitive: access rights are needed
they must not be lost: central backups
25 devices are too many to look after one by one
= Client-server
:::

## Two shapes: star and mesh

K349 asks for exactly two topologies.

!net S=90,90 A=90,20 B=160,70 C=135,160 D=45,160 E=20,70 S-A S-B S-C S-D S-E 180x180 | Star: every device has one cable to the switch S in the middle

!net A=90,20 B=160,70 C=135,160 D=45,160 E=20,70 A-B A-C A-D A-E B-C B-D B-E C-D C-E D-E 180x180 | Full mesh: every device is linked to every other

| | Star | Mesh |
| one link breaks | only that device is off | data take another way |
| the middle breaks | everything stops | there is no middle |
| cost | few cables | many links |

**Counting links.** A star with 5 devices needs 5 cables. In a full mesh each of the 5 devices has 4 partners, which makes 5 × 4 = 20 ends, and each link has two ends: 10 links.

::: 8 devices in a full mesh
? How many links?
8 × 7 = 56 ends
56 ÷ 2 = 28
= 28 links, against 8 in a star
:::

```py
for n in (3, 5, 8, 20):
  print(n, "devices: star", n, "mesh", n * (n - 1) // 2)
---
3 devices: star 3 mesh 3
5 devices: star 5 mesh 10
8 devices: star 8 mesh 28
20 devices: star 20 mesh 190
```

From this table you see why a school does not cable its lab as a full mesh, and why wireless systems with a few boxes in a big flat do use a mesh: no cables, and a second way round the wall. Many meshes are only *partial*, with some links left out.

Bus and ring networks were part of older courses. If a book shows them, you may skip them for K349.

## Words that sound alike

- **bandwidth**: how much data can pass per second
- **switch**: joins devices *inside* one network
- **router**: joins one network to *another*
- **protocol**: the rules both sides follow

## Draw your home

Sketch every device at home that is online. Which link is wired? Where is the middle of the star? What would stop working if that box lost its power?
