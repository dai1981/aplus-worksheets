## Fifteen marks full of short forms

Unit 1 of the Class X paper is called Networking and brings 15 marks. A large part of it consists of short forms. To learn them like a telephone list is tiresome, and they are gone by the next week. It is easier to sort them by the question: **What does the user want to do?**

| I want to | Protocol | In full |
| open a page | HTTP, HTTPS | HyperText Transfer Protocol (Secure) |
| send a mail | SMTP | Simple Mail Transfer Protocol |
| fetch a mail | POP3, IMAP | Post Office Protocol; Internet Message Access Protocol |
| move files | FTP, SFTP, SCP | File Transfer Protocol; the other two are encrypted |
| work on a distant computer | Telnet, SSH | SSH (Secure Shell) is encrypted, Telnet is not |
| deliver at all | TCP/IP | Transmission Control Protocol / Internet Protocol |

See the pattern in the last column: for nearly every old protocol there is a younger one that does the same job in secret. HTTP and HTTPS, FTP and SFTP, Telnet and SSH. When a question asks for the difference, this is almost always the answer.

## TCP and IP: a team at the parcel office

IP writes the address on every packet and sends it on its way. It promises nothing. A packet may be late, arrive twice or be lost.

TCP is the careful colleague. It numbers the packets, waits for a receipt and sends again what is missing. At the other end it puts everything in the right order.

::: The missing packet
? A file is sent in packets 1 to 6. Packets 1, 2, 4, 5 and 6 arrive, in the order 2, 1, 5, 4, 6. What does TCP do?
It sorts them by number and finds the gap.
It has the missing one sent again.
= it asks for packet 3 and then hands over 1 to 6 in order
:::

## The way of an e-mail

Anu in Pune writes to Joseph in Aizawl.

!flow Anu’s app: SMTP ; Anu’s mail server: SMTP ; Joseph’s mail server ; Joseph’s app: IMAP or POP3 | SMTP pushes, IMAP and POP3 pull

SMTP is used twice, from the app to the server and from server to server. It only ever pushes. Joseph pulls the mail himself, whenever he likes. That is why he can switch off his phone and still lose nothing.

| | IMAP | POP3 |
| Where does the mail stay? | on the server | usually only on the device that fetched it |
| Phone and PC | both show the same | the second one may find nothing |
| Without a connection | only what was loaded | everything that was fetched |

## https in one picture

In HTTP your password travels like a postcard. In HTTPS it travels in a closed envelope. The s adds two things: encryption, and a **certificate** that shows that the name of the site is genuine. It does not show that the people behind it are honest.

## Server, client, browser

The syllabus asks for a handful of words around the web. Put them into one sentence: A **web browser** on the **client** asks a **web server** for a **web page**; the address is called **URL**, the page is written in **HTML**, and many pages together are a **web site**. If you can say this sentence without stopping, you have seven definitions at once.

::: Take the address apart
? `https://exam.example.in/x/result.html`: name the protocol, the server and the file.
Before :// stands the protocol.
Up to the next / stands the server.
= https; exam.example.in; result.html in the folder x
:::

An **e-mail address** has another form: `joseph@example.in`. Before the @ is the person, behind it the mail server.

## Topology: the shape of the cables

Some questions above ask about star and mesh. In a **star** every device has one cable to a switch in the middle. In a **mesh** the devices are connected with one another directly.

!net Switch=180,70 A=60,20 B=300,20 C=60,120 D=300,120 A-Switch B-Switch C-Switch D-Switch 360x140 | Star: four devices, four cables, one important point

- A cable breaks in the star: one device is cut off.
- The switch fails: all are cut off.
- A link breaks in the mesh: the data goes another way.

## Bandwidth and speed

**Bandwidth** says how much can go through in one second, in bits per second. Think of the lanes of a highway. More lanes do not make the car faster, but more cars get through. If forty students share a line of 100 Mbps, each has about 2.5 Mbps, which is just about enough for one video.

## From 3G to 5G, and SMS

The syllabus also names mobile technologies. **SMS** carries text, **MMS** also pictures and sound. The generations 3G, 4G and 5G differ in speed and delay: 3G made the web usable on a phone, 4G brought video, 5G adds very short delays and room for many devices at once.

## Three sentences that cost marks

- “SMTP receives mails.” It sends them. Receiving is done with IMAP or POP3.
- “HTTP is a language.” HTML is the language, HTTP the protocol that carries it.
- “FTP is secure.” Only SFTP and SCP are encrypted.

## A conversation in roles

Play the protocols. One person is the browser, one the DNS, one the server, one is TCP with numbered cards. The browser may say only what a browser says: “GET the page result.html, please.” One card is made to vanish on the way. The audience has to say after each step which protocol was speaking. With twelve cards you will need five minutes, and nobody will ever mix up SMTP and IMAP again.
