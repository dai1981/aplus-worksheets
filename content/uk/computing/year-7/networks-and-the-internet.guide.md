## A school at 8:45

At a quarter to nine 1,100 pupils and teachers log on, and 60 registers want to be saved. How do they all get to where they should be, without getting mixed up?

!net R=60,40,Router S=200,40,Switch A=60,140 B=150,140 C=240,140 W=330,140,Wi-Fi F=360,40,Server I=60,90,Internet R-S S-A S-B S-C S-W S-F R-I 440x180 | The LAN of a small school. A, B and C are computers.

- The **switch** is the hub of the building. It has learnt which device hangs on which cable, and sends each packet *only there*.
- The **wireless access point** is a switch without cables.
- The **server** keeps files and checks passwords.
- The **router** is the door to the outside.

::: Which way does it go?
? a) Computer A saves a file on the server. b) Computer A opens the BBC website.
= a) A – switch – server. The router is not needed. b) A – switch – router – internet
:::

::: What still works?
? The digger outside has cut the cable to the internet.
= Everything inside: saving on the server, printing. No websites, no email
:::

## Cable or Wi-Fi?

| | Cable | Wi-Fi |
| speed | steady | depends on distance and on how many share |
| moving about | no | yes |
| listening in | hard | possible from the car park, so it must be encrypted |
| cost | sockets and cables in each room | a few boxes |

::: Choose
? a) a class set of tablets b) the computers in the exam room c) the server
= a) Wi-Fi b) cable: nothing may go wrong c) cable: everybody wants something from it
:::

## Bandwidth and latency

People say "fast internet" and mean two different things.

- **Bandwidth**: how *much* gets through per second. The width of the motorway.
- **Latency** (*ping*): how *long* one packet takes. The length of the road.

::: Which matters more?
? a) downloading a 60 GB game b) a quick shooting game c) a video call
= a) bandwidth b) latency c) both, above all latency: otherwise you keep interrupting each other
:::

::: How long will it take?
? A file has 400 megabytes. The line can do 80 megabits per second. (1 byte = 8 bits)
400 × 8 = 3,200
3,200 ÷ 80 = 40
= 40 seconds. Many people forget the 8!
:::

## An envelope inside an envelope

In a packet there is more than your data: **from**, **to**, **number**, and a **check sum**, so that the receiver notices whether something was damaged on the way.

::: Check it like a router
? Rule: the last digit is the last digit of the sum of the others. Which packet is damaged? a) 4 7 2 | 3 b) 9 1 6 | 5
4 + 7 + 2 = 13; last digit 3, as it should be
9 + 1 + 6 = 16; last digit 6, not 5
= b). It must be sent again
:::

## DNS, in stages

*www.leedslibrary.example* is read from the **right**. One server knows who looks after *.example*. That one knows where *leedslibrary* is. And there somebody knows *www*. Your computer remembers the answer for a while, so that it does not have to ask every time.

::: Why does a moved website sometimes seem to be gone, but only for you?
= Your computer still has the old number in its memory
:::

## The internet is not the web, once more

::: Web or just internet?
? a) Your console looks for an update. b) You read the news in the browser. c) A lorry reports its position. d) A phone call by app.
= Web: b. The others use the internet without any web pages
:::

## How much is under the sea?

Almost all the data that leaves the UK does so through cables on the sea bed. When a fishing boat or an anchor tears one, special ships go out, fish up both ends, and join the fibres, each as thin as a hair, on deck. In 2022 the Shetland Islands were cut off in this way: card payments, phones, everything. Packets need **another way round**. If there is only one cable, or two are broken at the same time, the cleverest protocol is of no use.
