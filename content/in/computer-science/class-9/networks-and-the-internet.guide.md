## Four sizes of network in a single day

Morning: your earphones play a song from the phone. They are a network of two, no wider than you are. At school, forty PCs in the lab share one printer. The offices of the municipal corporation, spread over the city, use a common record of water bills. In the evening your mother draws money at an ATM in another state, and the bank’s computer in Mumbai agrees within seconds.

| Size | Reach | From the day above |
| PAN | a person, a few metres | phone and earphones by Bluetooth |
| LAN | a room, a building, a campus | the school lab |
| MAN | a town | offices of the corporation |
| WAN | states, countries, the world | the bank and its ATMs |

These four names are in the Class IX syllabus. The largest WAN of all is the **internet**, a network that joins networks.

## Switch and router, told apart for good

Picture a housing society with one gate. Inside, the watchman knows which flat belongs to whom and takes a letter straight to the door. That is a **switch**: it joins devices of one LAN and sends data only to the device that is meant. The man at the gate knows the roads outside. A letter for another town goes through him. That is a **router**: it joins different networks.

At home both live in one plastic box with a blinking light, together with the Wi-Fi antenna. So people call the box “the router”, and three jobs hide behind one name.

::: Which device is missing?
? In a new lab all 30 PCs can print on the common printer, but none can open a website. Which device or connection should be checked?
Printing works, so the PCs, the cables and the switch are fine.
Reaching another network is the job of the router.
= the router and its line to the ISP
:::

## What happens between Enter and the page

!flow You type a name ; DNS gives the number ; Packets go out ; Page is put together | The four stages of opening a website

1. Computers find each other by numbers, called **IP addresses**. People remember names. **DNS** is the telephone directory that turns the name into the number.
2. Your request is cut into **packets**. Each carries the address of the sender, the address of the receiver and its own number.
3. Routers pass the packets on. Two packets of the same picture may travel by different routes.
4. At the end they are sorted by number. If one is missing, it is asked for again.

Why cut anything into pieces? If one piece is damaged, only that piece must be sent again, and a broken line in one town can be avoided by going round it.

## Client and server are roles, not machines

A **server** offers something: a page, a file, a mailbox. A **client** asks for it. The same computer can do both. If your PC shares a folder with the lab, it is a server for that minute. In a **peer-to-peer** network every computer has the same rank, and there is no central machine. That is cheap for five PCs and confusing for five hundred.

## Protocols: who speaks when, and how

When two people meet on a narrow bridge, a habit decides who waits. Computers need such rules in writing. A protocol is that set of rules.

| Job | Protocol | Remember it by |
| fetch a web page | HTTP, HTTPS | the first letters in every address |
| send a mail | SMTP | S as in send |
| read mail that stays on the server | IMAP | the same mails on phone and PC |
| cut into packets and check arrival | TCP | nothing may be lost |
| give each packet its address | IP | the number of the receiver |

::: The mail that appears twice
? Farhan reads a mail on his phone. In the evening it is still there on the PC. Which protocol fits, SMTP or IMAP?
SMTP only carries mail towards a server.
IMAP shows what lies on the server and leaves it there.
= IMAP
:::

## The cloud has an address

“It is in the cloud” means that it lies on a computer in somebody’s building, reached through the internet. CBSE asks you to know two forms. A **public cloud** is offered to everybody, like the storage behind a free mail account. A **private cloud** serves one organisation only, for instance a hospital that wants to keep its records apart.

The cloud has good sides: your file survives a stolen phone, and three people can write in one document. It has a price too. Without a connection you see nothing, and you trust the owner of the building.

## Wrong sentences that sound right

- “The internet and the web are the same.” The web is one service on the internet. Mail and video calls are others.
- “Wi-Fi is the internet.” Wi-Fi is a LAN without a cable.
- “More devices make the line faster.” They share it, so each gets less.

## Draw the network you live in

Take a sheet of paper. Draw every device at home that talks to another one, with lines for cables and waves for wireless. Mark the box that leads outside. Then cover one line with your finger and say what stops working. If you can answer that for every line, you have understood this page.
