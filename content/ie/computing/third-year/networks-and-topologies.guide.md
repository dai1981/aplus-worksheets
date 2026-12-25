## A town that lives for three days

Every September a huge ploughing championship turns a few farms into a town with streets, banks and radio studios. On Monday there is grass. On Tuesday tens of thousands of people want to pay by card. Somebody has to build a network in a field. Let us be that somebody, and meet every word of this topic on the way.

## First decision: how big?

Everything inside the fence is ours: our cables, our aerials. A network on one site with the owner’s own equipment is a **LAN**. The banks in the tents have to reach their computers in Dublin, and for that they use lines that belong to a telecoms company. A network over long distances, on hired lines, is a **WAN**. The internet is the largest of them.

*It is not the number of devices that decides*. A school with 900 computers still has a LAN.

## Second decision: who is in charge?

| | Client–server | Peer-to-peer |
| Idea | one strong computer serves the rest | all are equal |
| For | one place for backup, accounts and rules | no server to pay for |
| Against | if the server is down, everybody waits | each one has to look after itself |
| Fits | schools, banks, our ticket office | two laptops sharing a folder |

## Third decision: what shape?

Inside each tent we choose a **star**: every till has its own cable to a switch. If somebody trips over one cable, one till is out, and we know at once which one. If the switch dies, the tent is out, so we keep a second one in the van.

Between the tents we choose a **mesh** of aerials on poles. If a lorry stands in the way of one link, the data goes round by another pole.

!draw 460 200 ; - 120,50 230,30 B 3 ; - 230,30 340,60 B 3 ; - 120,50 150,140 B 3 ; - 150,140 310,150 B 3 ; - 340,60 310,150 B 3 ; - 230,30 310,150 B 3 ; - 120,50 60,20 K 2 ; - 120,50 40,60 K 2 ; - 120,50 60,100 K 2 ; - 340,60 410,30 K 2 ; - 340,60 420,80 K 2 ; o 120 50 12 G ; o 230 30 12 G ; o 340 60 12 G ; o 150 140 12 G ; o 310 150 12 G ; o 60 20 6 O ; o 40 60 6 O ; o 60 100 6 O ; o 410 30 6 O ; o 420 80 6 O ; t 230 190 "green: poles in a mesh    orange: tills in a star" 13 K | Real networks mix the shapes.

How many links does a *full* mesh need, in which each is joined to each? With 5 poles every one has 4 links, that makes 5 × 4 = 20, but each link has been counted from both ends. So 20 ÷ 2 = 10. In general **n × (n − 1) ÷ 2**. With 30 devices it would be 435 cables, and now you know why nobody does that in a classroom.

## The boxes in the van

- **Switch:** joins devices in one LAN and sends each message only to the right one.
- **Router:** joins our LAN to the internet and chooses the way.
- **Wireless access point:** a door by radio.
- **NIC:** the network part inside each device.
- **Cable:** copper for the last metres, *fibre* from the road, since light in glass goes further and is not disturbed by generators.

## Tuesday, eleven o’clock: “The Wi-Fi is slow”

**Bandwidth** is how much data can pass in a second. All users share it. If 200 people share 100 megabits, there is half a megabit for each.

::: Find the brake
? What would you check?
Too many people on one access point: put up more, on different channels.
Too far away, or a steel wall in between: move it, or use a cable.
Microwave ovens in the chip van disturb the common 2.4 GHz channel: change to 5 GHz.
The line from the field to the road is too thin: then none of the other steps will help.
= A network is as fast as its narrowest place.
:::

**Latency** is something else: the *delay* until the first bit arrives. A film needs bandwidth. A game or a phone call needs low latency.

## Where do the web pages live?

The programme of the event is not stored in the field. It is **hosted** on a web server in a data centre, which is always on and has a fast line. When a visitor types the name, **DNS** looks up the IP address, and the browser asks that server for the page. If the field loses its connection, the page is still there for the rest of the world.

## Wired or wireless?

Tills on a cable, visitors on the radio. A cable is steadier and harder to listen to. The radio lets people walk about, and it has to be encrypted, because anybody in the car park can receive it too.

## Check yourself

1. In a star with 12 computers one cable breaks. How many computers are cut off?
2. How many links has a full mesh of 7 devices?
3. A video call stutters although the download of a film is quick. Which word explains it?

*Answers: 1. One. 2. 21. 3. Latency.*
