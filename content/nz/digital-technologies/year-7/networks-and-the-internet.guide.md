## The school on the hill and the school on the island

Two schools, one shared lesson. On the hill, forty laptops hang on the Wi-Fi. On the island, the signal comes by satellite. How do the words get from one to the other?

!net Laptop=50,40 Printer=50,130 Switch=150,85 Router=240,85 Internet=340,85 Router2=440,85,Router Laptop-Switch Printer-Switch Switch-Router Router-Internet Internet-Router2 500x170 | Inside the school a switch, at the edge a router

- A **switch** joins the devices inside a building. It is like the person who hands out the mail in the staffroom.
- A **router** joins *networks*. It is like the post office.
- An **access point** lets devices in without a cable.

The box at home usually does all three jobs at once, and people call it "the modem" or "the Wi-Fi".

::: Which of them is broken?
? Printing from the laptop works. No page on the web opens on any laptop.
= The switch works, because the printer is reached. Look at the router, or at the line behind it
? Now nothing works on **one** laptop, and everything on the others.
= The laptop itself: its Wi-Fi may be off
:::

Finding out what **still** works is half the repair.

## Two kinds of address

| | IP address | Name |
| example | 203.0.113.7 | www.example.school.nz |
| good for | machines | people |
| can change? | often | hardly ever |

**DNS** translates the name into the number. If only DNS is broken, the whole internet *seems* to be down, though every cable is fine.

## Packets have a label

| On the label | What for |
| from, to | so it arrives, and an answer can come back |
| number, how many | so it can be put in order |
| a check number | so damage is noticed |

::: Damaged on the way
? A packet says: my bytes are 12, 30, 7, and my check number is 49. What arrives is 12, 80, 7. Does the receiver notice?
= Yes. 12 + 80 + 7 = 99 and not 49. It throws the packet away and asks for it again
? What if 30, 12, 7 arrives?
= The sum is still 49. A plain sum does not see that two have changed places. Real check numbers are cleverer
:::

## Rules for talking

A **protocol** is an agreement: who speaks first, how long you wait, how you say goodbye.

| Protocol | For |
| HTTP, HTTPS | web pages; the S means locked |
| SMTP | sending e-mail |
| POP, IMAP | fetching e-mail |
| FTP | moving files |
| TCP | splitting up, numbering, asking again |
| IP | addresses |

::: POP or IMAP?
? Dad reads mail on the phone, and later it is missing on the laptop. Which is it?
= Probably POP: it takes the mail off the server. IMAP leaves it there, and all devices see the same
:::

## Wide or quick?

**Bandwidth** is how much fits through in a second. **Latency** is how long the first bit takes.

::: The island
? A satellite that stands 36 000 km up is used. The signal flies up and down again at 300 000 km a second. How long is that, one way?
= 72 000 ÷ 300 000 = 0.24 seconds. There and back about half a second
? What does this spoil: a film or a talk?
= The talk. Two people keep starting at the same moment. A film does not mind. Newer satellites fly much lower, and the wait nearly disappears
:::

## Not only one way through

If each of the island's messages goes by one cable, a dragging anchor can cut off everybody. That is why important places have two ways, and why the internet was planned as a **net** and not as a star.

## At home

Do a cable-and-Wi-Fi inventory: how many devices hang on your router right now? Most families guess six and find twenty. Then ask which of them really need to be there.

## Try it yourself

Draw the network of your school as you think it is. Then ask whoever looks after it to correct your drawing. The corrections are the lesson.
