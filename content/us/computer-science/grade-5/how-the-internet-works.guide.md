## What happens in one second

You type **www.example.com** and press Enter. Let us follow it in slow motion.

!time Step 1=You press Enter ; Step 2=DNS looks up the number of the server ; Step 3=Your browser asks the server for the page ; Step 4=Routers pass the packets along ; Step 5=The server sends the page in packets ; Step 6=The browser puts it together | All of this in less than one second

## Names and numbers

People remember names. Computers need numbers. You do not know the phone number of Grandma by heart; you tap "Grandma," and the phone looks it up. The **DNS** (Domain Name System) is the contact list of the internet.

- You type: *www.example.com*
- DNS answers with an **IP address** such as *93.184.216.34*

::: DNS is on strike
? The DNS does not work. But you happen to know the IP address of a page. Can you still open it?
= Often yes, by typing the number. The page is there; only the "contact list" is missing.
:::

**Read a web address from right to left:** in *news.bbc.co.uk* the *uk* is the country, *bbc* the owner, *news* a part of it. That helps against fakes: **amazon.example-shop.com** belongs to *example-shop.com*, and not to Amazon!

## Request and response

It is always a little conversation:

- **Client** (your browser): "GET me the page /animals/cats.html, please."
- **Server:** "200 – OK, here it is." Or: "**404** – not found."

::: What does 404 mean?
? You see "404 Not Found." Is your Wi-Fi broken? Is the server broken?
Somebody *answered* you! So the way there and back works.
= Neither. The server is there, but this page does not exist (any more). Check the spelling.
:::

One page is not one file. Your browser asks for the text first. In it stands: "Here comes a picture, there a second one." So it asks again, often 50 times for one single page.

## The trip of a packet

!net A=46,95,@You R1=130,95,R1 R2=205,40,R2 R3=205,150,R3 R4=285,95,R4 S=340,95,!Server A-R1:1 R1=R2:3 R1-R3:9 R2=R4:4 R3-R4:2 R4=S:1 390x190 | Each router (R) knows only the next best step, not the whole way.

::: Which way is faster?
? The numbers are milliseconds. Compare the way over R2 with the way over R3.
Over R2: 1 + 3 + 4 + 1 = 9. Over R3: 1 + 9 + 2 + 1 = 13.
= Over R2. If the cable between R1 and R2 breaks, the packets go over R3. It is slower, but they arrive.
:::

This was the great idea in the 1960s: a network *without a center*. If one part fails, the rest goes on working.

**Where is the internet?** In very real things: over 500 cables on the floor of the oceans, some no thicker than a garden hose; halls full of servers; towers for cell phones; and the little box in your hallway. Only a small part goes through satellites.

## Rules that everybody follows

If you speak Japanese and I speak Spanish, we need a language that both know. For computers such rules are called **protocols**.

| Protocol | Job |
| **IP** | addresses on the packets |
| **TCP** | checks that all packets arrive and puts them in order |
| **HTTP** | asks for pages |
| **HTTPS** | the same, but locked so that nobody on the way can read it |

::: Postcard or letter?
? HTTP is like a postcard: everybody who carries it can read it. What is HTTPS like?
= Like a letter in a locked box. Type passwords only on pages that begin with *https*. (And remember: the box is locked, but it can still go to a thief!)
:::

## Lost and found

TCP counts. The server sends packets 1 to 5. Your computer says "Got it" for each one. For packet 3 nothing comes back. After a short wait the server sends it again.

For a **live video call** this would be useless. Who wants to hear a word from three seconds ago? So another protocol is used there (UDP), which simply leaves out what is lost. That is why the picture sometimes gets blocky.

## Explain it to a friend

Play the whole thing with five people: *You, DNS, two routers, server*. Use notes of paper. Say what you do. Then answer: Which roles see your message? Who knows both addresses? What would you have to change so that nobody on the way can read it?
