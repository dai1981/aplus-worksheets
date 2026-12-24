## Penguin parade, live

You're sitting in Alice Springs and want to see the little penguins come out of the sea on Phillip Island. You type in the address and press Enter. Before the first penguin appears, the following has happened:

!flow ask_for_the_number ; ask_for_the_page ; packets_set_off ; picture_put_together | Four steps, less than a second.

## Step 1: What number is that?

People remember names, computers use numbers. **DNS** is like the contacts on your phone: name → number, the **IP address**.

::: What would happen without DNS?
= You'd have to type in something like 203.0.113.25 instead of *penguins.example*. It would work, but nobody would remember it
:::

## Step 2: Who's asking, who's answering?

Your tablet is the **client** (the guest). The **server** is the computer that has the page and gives it to anyone who asks. A server is a computer like yours, but it's on day and night and answers thousands at the same time.

::: Client or server?
? a) Your phone loads a map. b) The computer that stores all the maps. c) Your friend's console gets an update.
= a) client b) server c) client
:::

## Step 3: On the way

The picture's cut up into numbered **packets**. Each one is passed on by **routers**, from Victoria through South Australia to the Red Centre, or, if a digger has just cut through a cable, by another way.

::: Why not all in one piece?
? Name two reasons
= If something's lost, only a small piece has to be sent again. And one big file doesn't block the road for everyone else
:::

## Step 4: Put it together

Your device sorts by number. If 17 is missing, it asks for 17. With a **live** picture it often doesn't wait: better one little square missing than a penguin that arrives five seconds late.

## Two sorts of fast

- **How much** gets through at once: a wide road.
- **How long** one packet takes: a short way.

::: What do you need?
? a) download a whole film b) play against someone in Hobart in real time
= a) a wide road b) a short way
:::

## Who does it belong to?

Nobody, and many. The cables belong to companies, the servers to schools, shops, governments, private people. It only works because everybody keeps to the same **rules** (protocols).

::: Right or wrong?
? a) *The internet is in a building in America.* b) *Wi-Fi is the internet.* c) *If one server breaks down, the internet's gone.*
= All wrong. a) it's everywhere b) Wi-Fi is only the last few metres to your router c) just that server's pages are gone
:::

## Measure the way

Ask an adult to run *tracert* (Windows) or *traceroute* (Mac) with a web address. You'll see every router that your packet goes past, with the time in milliseconds. Count the stops to a page in Australia and to one in Europe. What about the times? Draw your two routes on a world map, with question marks where you're guessing.
