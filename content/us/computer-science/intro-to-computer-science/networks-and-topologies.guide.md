## LAN and WAN: who owns the cables?

- **LAN** (local area network): one building or campus, *your own* cables and switches. School, home.
- **WAN** (wide area network): connects places far apart over lines that are *rented* from others. A bank with 200 branches. The largest WAN is the internet.

*Do not decide only by the distance.* Ask who owns the hardware.

## Each device has one job

!net L=30,40,PC K=30,110,PC A=112,18,Wi-Fi S=112,75,Switch R=205,75,Router I=310,75,Internet F=112,132,Server L-S K-S A~S S-R R-I F-S 364x155 | A home or school network.

| Device | Job | Knows |
| **NIC** | connects one device to the network | its own MAC address |
| **switch** | sends data *within* the LAN to exactly the right device | MAC addresses |
| **wireless access point** | makes radio waves out of cable signals | |
| **router** | connects *different* networks | IP addresses |

::: Switch or router?
? (a) A PC sends a file to the printer next door. (b) A PC opens a web page in Japan.
= (a) The switch is enough. (b) Switch, then router.
:::

The little box from your internet provider at home is all of these in one: router, switch, access point, and modem.

## Client–server or peer-to-peer

| | Client–server | Peer-to-peer |
| who has the data? | the server | everybody |
| login, rights | in one place | on each device by itself |
| backup | central | everybody for himself |
| if it breaks | server down: nobody can work | the others go on |
| cost | server and an administrator | nearly nothing |
| suitable for | school, company, web shop | two laptops at home, some file sharing |

::: An office grows
? Three people share files directly from PC to PC. Now there are 40. Name two reasons for a server.
= Backups and updates happen in one place; rights can be controlled centrally; nobody has to leave his PC on so that others can get at a file.
:::

## Star or mesh?

**Star:** each device has its own cable to the center. If one cable breaks, only one is out. But the center is a **single point of failure**.

**Mesh:** many ways lead to the goal. In a *full* mesh each one is connected with each other.

::: Cables
? How many connections has a full mesh with 6 devices?
6 × 5 ÷ 2
= 15. With 30 devices 435! That is why in practice one uses a *partial* mesh: only the important places are connected several times.
:::

Mesh Wi-Fi at home, smart lamps, and above all the internet work in this way. It was built so that messages would still arrive if some of the stations failed.

## What makes a network slow?

**Bandwidth** is how *much* can go through per second: the number of lanes on the highway. **Latency** is how *long* a single car needs.

::: A game or a movie?
? Connection A: 500 Mb/s, latency 150 ms. Connection B: 50 Mb/s, latency 10 ms. Which one for (a) an online shooter (b) downloading a 40 GB film?
= (a) B: the reaction counts, and there is little data. (b) A.
:::

| Cause | Remedy |
| too many users at the same time | more bandwidth, limits |
| walls, microwave, distance | access point closer by, or a cable |
| copper instead of glass | fiber-optic cable |
| old switch | faster hardware |

::: Share it fairly
? 200 Mb/s are shared by 25 students. A video needs 5 Mb/s. Is it enough?
200 ÷ 25 = 8 Mb/s for each
= Yes. But not any more with 50 students: 4 Mb/s.
:::

## Wire or air?

| | Cable | Wi-Fi |
| speed | constant, up to 10 Gb/s | varies |
| freedom | none | full |
| disturbances | hardly any | neighbors, walls |
| safety | you must get to the cable | it goes through the wall: encrypt! |

*2.4 or 5 GHz?* The low frequency reaches further and goes better through walls. The high one is faster, but shorter.

## What is the internet, and what is it not?

The **internet** is the network of cables, routers, and computers. The **World Wide Web** is only *one* service on it: the pages. Email, games, and video calls are others. "The internet is down" and "This page is down" are two very different things.

- **Hosting:** your page lies on a server that runs day and night.
- **DNS:** finds the IP address that belongs to the name.
- **The cloud:** storage and computing power in somebody else's data center.

About 99% of the traffic between the continents does not go through satellites but through cables on the bottom of the sea, as thick as a garden hose.

::: Troubleshooting like a pro
? No web page opens on Mia's laptop. What do you ask, from the inside to the outside?
1. Is the Wi-Fi on? 2. Does it work on other devices? 3. Does the router answer? 4. Does an IP address work? 5. Only one page, or all?
= Each question cuts the number of possible causes in half. That is binary search in real life!
:::

**Draw it:** make a map of your home network. Which devices are there, by cable or by air? Mark the single point of failure. Most families are surprised by how many devices they have.
