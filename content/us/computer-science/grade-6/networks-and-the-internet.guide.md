## Who does what?

!net P1=44,40,PC P2=44,95,PC SV=52,155,File_server SW=140,95,@Switch R=222,95,@Router I=316,95,!Internet P1-SW P2-SW SV-SW SW-R R-I 370x190 | A school network. Behind the router the rest of the world begins.

| Device | Job | Picture |
| **network card (NIC)** | connects one computer to the network | the ear and mouth |
| **switch** | hands data to the right device *inside* the LAN | the mail room of the school |
| **access point** | does the same by radio | a switch without wires |
| **router** | connects different networks and finds the way | the post office |
| **modem** | turns signals for the cable or phone line | the translator |

At home one single box is often router, switch, access point, and modem together. That is why people say "router" to everything.

::: Inside or out?
? You send a file (a) to the printer in the same room and (b) to your aunt in Spain. Does it go through the router?
= (a) No, the switch is enough. (b) Yes.
:::

## LAN and WAN

A **LAN** covers one building or site, and you own it. A **WAN** joins places that are far apart, and it uses lines of telephone companies. A bank with 200 offices has 200 LANs and one WAN. The **internet** is the largest WAN: a network of networks.

And the **World Wide Web**? Only the pages and links. Email and online games use the internet, but they do not use the web.

## Two addresses for one computer

| | **IP address** | **MAC address** |
| Example | 192.168.1.23 | 3C:22:FB:4A:9E:01 |
| Who gives it? | the network | the factory |
| Does it change? | yes, in a café you get another one | no (normally) |
| Like | your postal address | your fingerprint |

::: Why two?
? The router of the café has never seen your laptop. How do others find it on the internet?
= By the IP address that the café gives it. The MAC address is used only on the last few yards, inside the LAN.
:::

An **IPv4** address has four numbers from 0 to 255. Why 255? Each number is one byte! That gives about 4.3 billion addresses, and they are not enough any more. **IPv6** has far longer ones.

## A web page in five steps

1. You type *www.example.com*.
2. Your computer asks a **DNS** server for the IP address.
3. It sends a request to that address, cut into packets.
4. **Routers** hand the packets on, from one to the next. Each one has a table with the best next step.
5. The **server** answers; your computer puts the packets in order and shows the page.

## Protocols: the rules of the game

If you call somebody, you say "Hello?" and not the end of the story first. Nobody forces you, but everybody expects it. A **protocol** is such an agreement for computers.

| Protocol | Agreement about |
| **TCP** | cut up, number, confirm, send again what is lost |
| **IP** | addresses and the way |
| **HTTP / HTTPS** | web pages; the S means encrypted |
| **SMTP** | sending email |
| **IMAP** | reading email that stays on the server |
| **FTP** | moving files |

::: Packet detective
? Packets arrive: 1, 2, 4, 5, 3, 7, 8. The sender said there are 8. What does TCP do?
Sort them, and look for the gap.
= Number 6 is missing. The receiver does not confirm it, and so it is sent again.
:::

## Client–server and peer-to-peer

- **Client–server:** clients ask, one strong server answers. Easy to look after, but if the server fails, nobody can work.
- **Peer-to-peer:** all are equal and share directly with each other. No boss, but also nobody who takes care of backups.

## Wired or wireless?

| | Cable | Wi-Fi |
| speed | steady | shared, weaker through walls |
| safety | you must get to the cable | anyone nearby can receive it: use **encryption** |
| freedom | stay at the desk | walk around |

::: Slow in the bedroom
? In the living room there are 200 Mbps, and in the bedroom there are 12. Is the internet provider to blame?
Test with a cable at the router first.
= Probably not. The walls weaken the radio waves. An access point in the hallway helps.
:::

## How fast is fast?

A 90 MB file, connection 60 Mbps. Careful: MB are bytes, Mb are bits! 90 × 8 = 720 megabits. 720 ÷ 60 = **12 seconds**. In practice it takes a bit longer, because every packet also carries its "envelope."

**Do it yourself:** draw your home network with all devices. Mark cables with solid lines and Wi-Fi with dashed ones. At which point does everything stop if one box breaks?
