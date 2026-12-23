## Two people, one language

You call somebody. The phone rings, he says "Hello?", you say your name, you talk, you say goodbye. Nobody wrote these rules on the wall, but both know them. Computers need such rules as well, and exactly. A **protocol** is a set of rules for how devices talk to each other.

| Protocol | Job | You meet it when … |
| **HTTP** | brings web pages | you open a page |
| **HTTPS** | the same, but encrypted | there is a lock in the browser |
| **FTP** | moves files | somebody uploads a website |
| **SMTP** | *sends* email | you press "Send" |
| **IMAP** | reads email and leaves it on the server | phone and laptop show the same |
| **POP** | downloads email to one device | older mail programs |
| **IP** | addresses and routes the packets | always |
| **TCP** | checks that all is there, in order | nearly always |

*A little help:* **S**MTP **s**ends. **I**MAP: **I** see my mail everywhere. POP: *pops* it off the server.

::: Which one is it?
? (a) Lea reads the same email on her phone and on her tablet. (b) A bank page. (c) Your mail goes from your computer to the mail server.
= (a) IMAP (b) HTTPS (c) SMTP
:::

## A message on its way

You send a photo. It does not travel in one piece. It is cut into **packets**.

!cells TO:_Leo* 1_of_3 data FROM:_Mia noidx | One packet: addresses and number outside, a piece of the photo inside.

1. **TCP** cuts the photo into pieces and numbers them.
2. **IP** writes the addresses on them: from and to.
3. **Routers** look at the address and pass each packet on. Packets may take different ways!
4. On the other side **TCP** puts them in order. Is number 2 missing? "Please send it again."

::: Why cut it up?
? Name two good reasons.
= If something gets lost, only *one* small piece must be sent again. And nobody blocks the line: the packets of many people take turns.
:::

TCP takes time for its checks. In a video call it is better to lose a tiny bit of the picture than to wait. There another protocol, UDP, is often used: fast, but without a guarantee.

## Layers: everybody has one job

You write a letter and put it in the envelope. The mail carrier does not read it. The truck driver does not know the streets. Still it arrives. The internet has layers in the same way:

| Layer | Asks | Example |
| application | *What* do we want to say? | HTTP, SMTP |
| transport | Did *all* arrive? | TCP |
| internet | *Where* does it go? | IP |
| link | *How* do the bits get through the wire or air? | Ethernet, Wi-Fi |

The great advantage: you can change one layer without touching the others. When Wi-Fi came, nobody had to rewrite the web.

## The shape of a network

!net S=90,75,Switch A=90,18,PC B=20,60,PC C=45,135,PC D=135,135,PC E=160,60,PC S=A S=B S=C S=D S=E F=275,18,1 G=215,70,2 H=335,70,3 I=235,138,4 J=315,138,5 F-G F-H F-I F-J G-H G-I G-J H-I H-J I-J 364x160 | Left: star. Right: full mesh of five devices.

| | Star | Mesh |
| one cable breaks | only one PC is off | nothing happens, there are other ways |
| the switch breaks | **everything** is off | there is no center |
| cost | cheap | many cables |
| used in | schools, homes | the internet, smart home devices |

::: How many cables?
? A full mesh connects each device with each other one. How many cables for 5 devices? For 10?
Each of the 5 has 4 neighbors: 5 × 4 = 20. But then every cable is counted twice: 20 ÷ 2 = 10.
10 × 9 ÷ 2 = 45
= 10 and 45. In a star it would be 5 and 10.
:::

## Client and server

Your browser is a **client**: it asks. The computer with the web page is a **server**: it answers. In a **peer-to-peer** network all are equal: each one can ask and give.

## Names for people, numbers for machines

You type *example.com*, but the packets need an IP address such as 93.184.215.14. Who knows both? The **DNS**, the phone book of the internet.

!flow You type a name ; DNS gives the number ; Browser asks the server ; Page appears | It takes only some milliseconds.

::: Find the fault
? The page example.com does not load. But if you type the IP address of the server, it does.
The connection works. Only the translation is missing.
= DNS is not working.
:::

## IP address or MAC address?

- The **IP address** is like your postal address. If you move to another network, you get a new one.
- The **MAC address** is like a serial number. It belongs to the network card.

**A game for the class:** write a sentence on a card, cut it into five pieces, and number them. Pass them through the room on different ways. One "router" secretly drops a piece. Can the receiver find out which one is missing, and get it back? Congratulations, you have just played TCP.
