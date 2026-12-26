## Who speaks first on the telephone?

In one house the caller says “Hello”, in another the one who picks up. If both wait, nothing happens. Computers cannot get out of this with a laugh. They need a **protocol**: rules on who begins, what the message looks like, what happens if a part gets lost.

## Ten abbreviations in four drawers

| Drawer | Protocol | Its job |
| Web | HTTP | carries web pages |
| | HTTPS | the same, encrypted |
| Mail | SMTP | **sends** e-mail |
| | POP3 | **fetches** it from the server |
| Files, access | FTP | transfers files |
| | TELNET | works on a distant computer |
| Foundation | TCP | cuts into packets, checks, puts in order |
| | IP | addresses and routes the packets |
| | PPP | direct line between two points |
| Voice | VoIP | speech as data packets |

In the examination full forms are asked: Hypertext Transfer Protocol, Simple Mail Transfer Protocol, Post Office Protocol (version 3), File Transfer Protocol, Transmission Control Protocol / Internet Protocol, Point-to-Point Protocol, Voice over Internet Protocol. TELNET comes from *teletype network*.

::: Follow a mail
? Rukhsar in Srinagar writes to Joseph in Thrissur. Which protocols are at work?
From her program to her server, and from there to his server: it is being *sent*.
From his server to his PC: he *fetches* it.
= SMTP, SMTP, POP3, and TCP/IP beneath all three
:::

The memory aid: **S**MTP **s**ends, **PO**P is the **po**st office where you collect.

TELNET sends everything openly, including the password. Today one uses SSH instead. For the board it is enough to know what TELNET is for.

## TCP/IP: registered post for packets

Suppose a photo of 3 MB is cut into 1500-byte pieces: about two thousand packets. IP writes the address on each and looks for the way, perhaps a different one for each packet. TCP numbers them, asks again for lost ones, and puts them in order. If one packet is missing, one packet is sent again and not the whole photo.

## Take a URL apart

`https://www.example.in/result/class12.html`

| Part | Name |
| `https` | protocol |
| `www.example.in` | domain name |
| `/result/class12.html` | path and file |

The **domain name** is thus a part of the **URL**, not the same thing. `.in` stands for India, `.edu` for education, `.com` for commerce. Since people remember names and computers need numbers, a **DNS server** turns the name into an **IP address** such as 203.0.113.25.

::: Domain or URL?
? Name both in `http://www.myschool.org/sports/kho-kho.html`.
The domain ends before the first single slash.
= domain: www.myschool.org; the whole line is the URL
:::

## The web is not the internet

The **internet** is the net of cables, routers and rules. The **World Wide Web** is one service on it, invented by Tim Berners-Lee in 1989: pages that are linked with each other. Mail, FTP and VoIP are other services. The roads are not the bus.

- **Website**: a group of pages under one domain.
- **Web page**: one of them.
- **Browser**: the program with which you view them.
- **Web server**: the computer that delivers them.
- **Web hosting**: renting room on such a server.

## HTML and XML: two sisters

| | HTML | XML |
| Purpose | shows data | stores and carries data |
| Tags | fixed: `<p>`, `<h1>` | you invent them: `<village>` |
| Strict? | forgives a lot | every tag must be closed; capitals count |

```html
<bus>
  <number>47C</number>
  <to>Adyar</to>
</bus>
```

This is XML: nobody has told a browser how a `<bus>` should look. But any program can find out where the bus goes.

::: Which sister?
? A weather station wants to send its readings to twelve different programs. HTML or XML?
It is about the data and their meaning, not about looks.
= XML
:::

## What does the lock mean?

HTTPS encrypts between your browser and the server. On the Wi-Fi of the café nobody can read along. It does **not** mean that the owner of the site is honest; a swindler can get a certificate too. Check the lock *and* the domain.

## Practice: one minute, one word

1. Uploading a finished site to the server → FTP
2. A call home over the internet → VoIP
3. Paying the examination fee → HTTPS
4. An old dial-up connection to the provider → PPP
5. Logging in to a machine in another town by command line → TELNET

Cover the right side, and then the left one.

## Letters through the classroom

Tear a sentence of 60 letters into packets of ten. On each write number, sender and receiver. The class passes them on by different ways; somebody keeps one back in secret. The receiver puts them in order and asks for the missing one. Then answer: Which of you was IP, which TCP? What would have happened without numbers? Whoever has played this once does not confuse the two again.
