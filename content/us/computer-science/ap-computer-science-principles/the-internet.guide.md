## A network of networks with no boss

Your home network, the school network, a company, a provider: each is a **computer network** of its own. The internet joins them. Nobody owns it as a whole. It works since all follow the same **open protocols**: rules that everybody can read and use for free.

::: Three levels
? Sort from small to large: internet, computing device, computer network. And what is a *computing system*?
= Device, network, internet. A computing *system* is a group of devices and programs that work together for a common purpose.
:::

## Who does what?

| Protocol | Job in one word | Remember |
| **IP** | addresses and forwards | the address on the envelope |
| **TCP** | makes complete | numbers, repeats, puts in order |
| **UDP** | simply sends | fast, without checking |
| **HTTP** | asks for pages | the language of the Web |
| **DNS** | looks up names | the phone book |

::: Who is it?
? (a) Packet 7 is missing: please send it again. (b) www.nasa.gov → an address. (c) A live video: better a gap than a pause. (d) GET /index.html
= (a) TCP (b) DNS (c) UDP (d) HTTP
:::

## The journey of a message

1. The message is cut into **packets**. Each gets **metadata**: source, destination, number.
2. Each router passes the packet on to the next. This is **routing**: it is *dynamic*, that is, not laid down beforehand.
3. Packets may take different ways and arrive *in the wrong order, late, or not at all*.
4. TCP sorts them and asks for the missing ones.

!net You=40,80,You A=140,35 B=140,125 C=230,35 D=230,125 S=325,80,Server You-A You>B A>D B>A C-S D>S A-C B-D 370x160 | The orange way is only one of several. If a line fails, the next packet takes another one.

::: Count the paths
? In the picture: which paths lead from You to Server without visiting any device twice?
Start with A: A–C, A–D, A–B–D
Start with B: B–D, B–A–C, B–A–D
= 6. Be systematic: first everything with A, then everything with B. Whoever jumps around forgets one.
:::

## Bandwidth

**The maximum amount of data that can be sent in a fixed time**, usually in *bits per second*.

::: Highway with lanes
? A connection has 80 Mb/s. How long does it take, at best, for 200 megabytes?
200 × 8 = 1,600 megabits
1,600 ÷ 80
= 20 seconds
:::

More bandwidth does not mean that each single packet *drives faster*. It means that more of them fit side by side.

## Scalability

A system is **scalable** if it can grow without having to be rebuilt. The internet was designed for a few hundred computers and today has billions of devices. Why was that possible? Because anybody who follows the protocols can join in, without asking for permission.

::: Did it work every time?
? Which thing was *not* planned large enough?
= The addresses. IPv4 has 32 bits, about 4.3 billion addresses. IPv6 has 128 bits. (So "scalable" does not mean "without any limit.")
:::

## Internet ≠ World Wide Web

| Internet | World Wide Web |
| cables, routers, protocols | pages, pictures, programs, linked with each other |
| since about 1969/1983 | since about 1990 |
| also carries email, games, calls | uses the internet through HTTP |

*The internet is the road. The Web is a chain of stores on it.*

## True or false in the exam

- "All packets of a file take the same way." **False.**
- "The packets arrive in the order in which they were sent." **False**, not necessarily.
- "The internet works only if all its parts work." **False:** see fault tolerance.
- "Each packet contains information about its destination." **True.**
- "The government controls the protocols." **False:** open standards.

::: Explain it in two sentences
? Why can you call somebody in Kenya with a completely different phone and another provider?
= Both devices follow the same open protocols. How the inside of each device works does not matter for the other one.
:::

**Act it out:** write a sentence, cut it into eight cards, number them, and put on each "from" and "to." Let your class pass them along on different ways. One card is allowed to disappear. The receiver plays TCP. You will never again forget how packets work.
