## A cattle station goes online

The homestead, the workshop, the shearers' quarters and 14 water tanks with sensors. The nearest neighbour's 60 km away. You've been asked to connect it all. Which parts do you need, and in which shape?

!net R=60,100 S=190,100 H=330,30 W=330,100 Q=330,170 I=60,30 I-R R-S S-H S-W S-Q 430x200 | I internet by satellite, R router, S switch, H homestead, W workshop, Q quarters.

| Part | Job |
| **NIC** | the plug or chip in the device itself |
| **switch** | connects the devices **inside**, sends only to the right one |
| **wireless access point** | the same, by radio |
| **router** | the gate between two networks: station and internet |

::: What's missing if ...?
? a) the workshop can print, but nobody gets onto the internet b) only the tablets have nothing, the PCs are fine c) one single PC sees nothing at all
= look first at a) the router (or the satellite) b) the access point c) its NIC or its cable
:::

## LAN and WAN

The station is a **LAN**: a small area, your own cables. The connection of all the stations of the company in three states is a **WAN**: far apart, and the lines are rented from a telco.

::: Is the size on the map what counts?
= Not only that: ask who **owns** the lines as well. A mine with 20 km of its own cable can still be called a LAN
:::

## Who's the boss?

**Client–server:** one machine keeps the files, the passwords, the backup. The others ask. **Peer-to-peer:** everybody's equal, everybody shares.

::: What do you recommend?
? a) a school with 900 students b) three friends in a holiday house with photos to swap
= a) client–server: one place for accounts and backups b) peer-to-peer: no server, no cost
:::

And the danger? With a server everybody's stuck when it breaks. With peer-to-peer, a file's gone when its owner switches off.

## Star or mesh?

::: The tanks are 3 km apart. The Wi-Fi reaches 4 km. The homestead's 20 km away.
= A star doesn't work: most of them don't reach the middle. **Mesh**: each tank passes on the message of the next one. If one breaks, it goes round another way
:::

| | Star | Mesh |
| one cable broken | one device gone | it looks for a detour |
| the middle broken | everything gone | there isn't one |
| cost | low | high (cable) |
| typical | school, office | sensors, backbone of the internet |

## Why's it so slow?

1. **Bandwidth:** how much fits through at a time (megabits a second).
2. **Users:** everybody gets a share.
3. **Latency:** how long one bit's on the way.
4. **Interference:** microwave, metal shed, neighbours on the same channel.
5. **Medium:** fibre > copper > radio, roughly.

::: 100 megabits a second, 25 students, each streaming with 5
25 × 5 = 125
= 25 too many: it'll jerk
:::

::: The satellite at 36,000 km. Why are games terrible with it, although the bandwidth's good?
Up, down, up, down: 144,000 km at 300,000 km a second
= about half a second before anything answers. Low satellites (about 550 km) hardly have this problem
:::

## The internet and the web

The **internet** is the connected networks: cables and routers. The **web** is one of the things that run on it. Others: email, video calls, games.

## Your plan

Draw the network of your school or your home, as well as you can find out: all devices, switch, router, access points, what's by cable and what by radio. Then three questions: Which part would hurt most if it broke? Where's the bottleneck in the evening? What would you improve first for $200?
