## Handshake, right hand, then the thumb

When you greet someone properly there is an order: hand, thumb, hand. If one of you does it differently, you both laugh. Computers cannot laugh. If they do not agree exactly, nothing works. Such an agreement is called a **protocol**.

## Seven that are worth knowing

| Protocol | Job |
| HTTP | fetches web pages |
| HTTPS | the same, encrypted |
| SMTP | **s**ends mail |
| POP3 | fetches mail and usually deletes it on the server |
| IMAP | reads mail that stays on the server |
| FTP | transfers files |
| TCP/IP | carries all of them |

In Term 4 of Grade 11 you set up and manage e-mail. There the question POP or IMAP is quite practical:

::: Which setting?
? Zanele reads her mail on her phone in the taxi and on the computer at home. Both should show the same.
= IMAP
:::

::: And here?
? A farmer has internet only on Fridays in town and wants to read the mails at home without a connection.
= POP3 (or IMAP with *keep offline*): the mails are then on his computer
:::

## Small s, great difference

With HTTP everybody on the way can read along. With HTTPS they see only gibberish. A shop that wants your card number over plain HTTP should not get it. But the padlock says only: *nobody else is listening*. It does not say: *the person at the other end is honest*.

## In layers, like a parcel

You write a letter (**application**). It is put into numbered envelopes (**transport**). Someone writes addresses on them (**internet**). A van drives them away (**link**). At the other end they are unpacked in the reverse order. The advantage: you can change from cable to Wi-Fi, that is, from one van to another, and need not rewrite the letter.

!steps Application: the message ; Transport: number the pieces ; Internet: write the addresses ; Link: send it off | On the way out from top to bottom, on arrival from bottom to top

::: Which layer?
? A packet arrives damaged and is sent again.
= transport (TCP)
:::

## How much of it does CAT need?

Layers and the difference between MAC and IP addresses are treated thoroughly in *Information Technology*. In the CAT plan you will find instead: **LAN and WLAN, intranet, Wi-Fi standards (802.11), LTE, communication over the internet**. So here are three words that the layers above do not mention but your paper does:

- **Intranet**: looks like the internet, but only for those inside the company or school.
- **Hotspot**: a place, or your phone, that offers Wi-Fi.
- **VoIP**: telephoning over the internet, with protocols of its own.

::: Internet or intranet?
? The staff of a hospital look up their shifts on a page which cannot be opened from outside.
= intranet
:::

## Two addresses, one device

The **MAC address** is burnt into the network card, like a chassis number. The **IP address** is given out by the network, like a parking bay. If you carry your laptop from school to the library, the first one stays and the second one changes.

::: What changed?
? A phone moves from Wi-Fi to mobile data.
= the IP address
:::

## Reading an error message

- *404 Not Found*: the server answers, but this page is not there. Check your spelling.
- *Server not found*: the **name** was not found. Typing mistake, or DNS has a problem.
- *Your connection is not private*: something is wrong with the certificate. Go back.

## Invent a protocol

Two groups stand at opposite ends of the school field. Without phones and without shouting they must send a time and a place across. Agree on: how do we start? How do we show letters or numbers? How do we say *“received”* and *“please repeat”*? How do we end? Write the rules on *one* page, then let a third group carry them out from the paper alone. Wherever they get stuck your protocol has a hole. The people who wrote TCP had exactly the same problem.
