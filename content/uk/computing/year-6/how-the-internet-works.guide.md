## What happens in the second after Enter

You type **www.example.org** and press Enter. Before you have breathed out, all this has happened:

!flow What_number_is_it? ; Please_send_the_page! ; Here,_in_packets ; Put_together | 1 DNS – 2 request – 3 answer – 4 your browser

## 1 The phone book nobody has to print

Computers don’t find each other by name. They use numbers, for example *93.184.215.14*. The **DNS** knows which number belongs to which name.

::: DNS in your head
? You want to ring Gran. You tap on "Gran". The phone rings *01382 …* Which part is the DNS?
= Your list of contacts: name in, number out
:::

::: What is broken?
? You type *www.example.org*: "Server not found." You type the number: the page comes up!
= The cable is fine. The DNS isn’t working (or there was a typing mistake in the name)
:::

## 2 Client and server: café and kitchen

You are sitting in a café. You are the **client**: you order. The kitchen is the **server**: it brings what you ordered. The waiter, who runs to and fro, is the internet.

::: Who is who?
? a) A laptop asks for a page. b) A computer in a hall in Ireland sends a film to 5,000 homes.
= a) client b) server
:::

A server is a computer like yours, only it never sleeps. Thousands of them stand in **data centres**, great halls that hum and get so warm that some of them are used to heat swimming pools.

## 3 Follow a packet

!net You=40,90 Router=130,90 ISP=220,40 Cable=220,140 Web=400,90,Server You-Router Router-ISP Router-Cable ISP-Web Cable-Web 450x180 | ISP is the firm that your family pays for the internet.

::: Which packets are missing?
? Packets 1 to 8 are on their way. There arrive: 3, 1, 2, 5, 8, 6, 7.
= Number 4. Your computer asks for it once more. All the others can stay
:::

::: How many packets?
? A photo is 3,000,000 bytes. About 1,500 bytes fit into one packet.
3,000,000 ÷ 1,500 = 2,000
= About 2,000 packets for one photo!
:::

## 4 The padlock

When there is a small padlock, or **https**, the packets travel in a sealed envelope. Nobody on the way can read them.

::: Is a page with a padlock always honest?
= **No!** It only says that nobody can listen in. A cheat can also use sealed envelopes. Look at the *name* in the address too
:::

::: Read the address
? Which one belongs to your bank *Mybank*? a) https://www.mybank.co.uk/login b) https://mybank.login-help.example
Read from the first single / backwards: that is where the owner is.
= a) belongs to *mybank.co.uk*. b) belongs to *login-help.example*
:::

## One net, many services

| Service | What for |
| World Wide Web | pages with links |
| email | letters |
| video calls | seeing Aunty in Karachi |
| shared documents | five of you writing one play |
| online games | well … |

::: Which would you use?
? Your class and a class in Norway want to compare the weather for a month.
= A shared table: everyone types in their own, and all see everything at once. And at the end a video call
:::

## Try it: who is quickest?

Four children are routers, one is DNS, one is a server, one is you. The "page" is a poem on six cards. Play it once with *all* the cards going one way, and once with two ways. Then take one router away. Does the poem still arrive?
