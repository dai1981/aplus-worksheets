## A balikbayan box

Tita Rose sends a box from Dubai to Iloilo. She packs it and writes a list. The company sticks on a label with address and number. A truck, a ship, another truck. Each of them looks only at **his** part: the driver does not care whether there is chocolate inside. In Iloilo everything is unpacked in reverse order.

A network does the same with your message. Every station on the way is a **layer**.

| Layer | What it adds | Known protocols |
| application | the content | HTTP, HTTPS, FTP, SMTP, IMAP |
| transport | packet number, port | TCP, UDP |
| internet | IP addresses | IP |
| link | the way to the next device | Ethernet, Wi-Fi |

## Why not one big program?

Because then you would have to rewrite your browser when you move from cable to Wi-Fi. With layers, you exchange one and the others do not notice. Different companies can build different parts, and they fit together, because the **standard** says how.

## A protocol is manners

*Hello? – Hello, who is this? – It’s Jun.* On the telephone, too, there are rules about who speaks when. TCP begins like that:

!flow PC: SYN ; Server: SYN-ACK ; PC: ACK ; Data | May I? – Yes, and may I? – Yes. Only then does the data travel.

TCP counts all packets and asks again for missing ones. A web page or a file must be complete. **UDP** does not ask back. In a video call, a lost picture is less annoying than a picture that comes late.

::: Which one?
? An installer of 2 GB; a live basketball stream.
the installer: one wrong byte and it is broken
the stream: yesterday’s dunk does not help
= TCP for the file; UDP is typical for live sound and pictures
:::

## The alphabet soup, sorted by task

| Task | Protocols |
| load a page | HTTP; encrypted: **HTTPS** |
| send mail | SMTP |
| read mail | IMAP: stays on the server; POP3: usually downloaded and removed |
| transfer files | FTP; encrypted: SFTP |
| find the address of a name | DNS |
| get an address of one’s own | DHCP |

## Two addresses for one device

The **MAC address** is like a birth certificate: it is given by the maker. The **IP address** is like the address of your house: it changes when you move. When you take your laptop from school to a café, the IP address changes and the MAC of the card stays. (Many phones show a random MAC to Wi-Fi networks to protect your privacy.)

## IPv4 is too small

Four numbers from 0 to 255 make about 4.3 billion addresses. There are more devices than that. So a whole household hides behind one public address, and at the same time **IPv6** arrives with 128 bits: `2001:db8::7`. The two colons stand for a row of zeros. In class you will configure IPv4 and meet IPv6 next to it.

## Layers as a search plan

When something does not work, climb from the bottom to the top.

1. **Link:** is the light on? is the cable in?
2. **Internet:** `ping` to the router, then to an address outside.
3. **Transport:** is the port blocked by a firewall?
4. **Application:** is only this page broken, or all of them?

If you begin at the top, you may reinstall the browser three times because of a cable that a cat has pulled out.

## Watch it

Open the command line and type `tracert` and a web address. Each line is a router on the way. How many stations are there between you and a page abroad? Where do the milliseconds jump? There, very probably, your question went under the sea.
