## Four people and one parcel

Your aunt knits a jumper for a cousin in Boston. She writes the card. A shop packs it. An airline finds the route. A van does the last mile. The driver need not know how to knit, and your aunt need not know the flight times. Each does **one job** and passes the parcel on.

A network is organised in the same way, in four **layers**.

| Layer | Its one job | Protocols |
| application | what the message means to a program | HTTP, HTTPS, FTP, SMTP, IMAP, POP |
| transport | cut it up, number the pieces, check that all arrive | TCP, UDP |
| internet | addresses and routes | IP |
| link | put the bits on *this* wire or *this* radio wave | Ethernet, Wi-Fi |

To remember the order from top to bottom, make your own sentence with A, T, I, L. *Aunts tie it lovingly* will do.

## Envelopes in envelopes

On the way down each layer adds a small label in front, called a *header*. On the other side the labels come off in the opposite order.

!cells noidx app: page~ / transport: TCP* page~ / internet: IP* TCP page~ / link: WiFi* IP TCP page~ | Each layer adds its own label and does not look at what is inside.

What stands on the labels? TCP writes the *number* of the piece, so that they can be put in order. IP writes the address of the *sender* and the *receiver*. The link layer writes the *MAC addresses* of the two neighbours on this short piece of the way.

So during the journey the IP addresses stay, and the MAC addresses change at every router. It is like a parcel: the name of the cousin stays on it, while the lorry changes.

## Why go to this trouble?

::: Change one thing
? You walk from the kitchen, where your laptop was on a cable, to the garden with Wi-Fi. What has to be changed in the browser?
Only the link layer is different now.
IP, TCP and HTTP do not notice.
= Nothing at all.
:::

That is the whole beauty of it. A layer can be replaced without touching the others. Firms can build one part and rely on the rest. And when something fails, you can look layer by layer: is the cable in? Has the device an IP address? Can the server be reached? Is only this one page broken?

**Standards** make it work across the world. A phone from Korea and a router from France understand each other because both keep to the same published rules.

## Two addresses for one device

| | MAC address | IP address |
| Given by | the maker | the network you join |
| Changes when you go to a friend’s house? | no | yes |
| Looks like | 3C:22:FB:0A:91:7E | 192.168.1.14 |
| Written in | hexadecimal, 48 bits | four numbers from 0 to 255, 32 bits |

32 bits give about 4.3 billion addresses. That sounded endless in 1981 and is less than one for each person now. The newer IPv6 uses 128 bits.

(Many phones today invent a random MAC address for each Wi-Fi so that shops cannot follow you from door to door. The simple rule “it never changes” has a hole.)

## TCP or UDP?

TCP is careful. It waits for a receipt and sends again what was lost. A web page or a bank transfer must be complete.

UDP throws the packets out and does not look back. For a live match or a phone call that is **better**. A syllable that comes two seconds late is of no use to anybody.

## Traps

- **IMAP or POP?** With IMAP the mail *stays* on the server and looks the same on all devices. POP fetches it down.
- **SMTP only sends.** For receiving you need one of the other two.
- **HTTP is not HTTPS.** The S stands for *secure*. Without it everybody on the way can read along.
- **Wi-Fi is not a company’s name for the internet.** It is a family of standards in the lowest layer.
- **The web is not the internet.** The web is one user of the network, in the top layer.

## Play it

Four pupils in a row are the layers, four others the receiving side. The first writes one sentence. The second cuts it into words and numbers them. The third puts each into an envelope with an address. The fourth carries them over *one at a time*, and may lose one on purpose. Does the other side notice, and who has to say so?

## Check yourself

1. In which layer does IP work, and in which SMTP?
2. Packets arrive in the order 2, 4, 1, 3. Who sorts that out?
3. Which address does a router use to choose the way?

*Answers: 1. Internet layer, application layer. 2. TCP. 3. The IP address.*
