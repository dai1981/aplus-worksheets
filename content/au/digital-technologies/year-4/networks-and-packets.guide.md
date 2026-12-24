## A piano for Coober Pedy

You can't put a piano in the post. But if you take it apart, number every piece and send 80 parcels, that works. In Coober Pedy somebody has the list and puts it together again. A photo travels through a network like that. Its parcels are called **packets**.

| On every packet | Why? |
| address of the receiver | so it gets there |
| address of the sender | so somebody can answer |
| number: 3 of 80 | so the order's right |
| a piece of the photo | the actual load |

::: Put it together
? Packets arrive: *3 ER, 1 WO, 4 A, 2 OM*. Sort them by number.
1 WO, 2 OM, 3 ER, 4 A
= WOOMERA. They didn't come in order, but that doesn't matter
:::

## One is missing

::: What happens?
? *1, 2, 4* are there. 3 has got lost.
= The receiver asks: "Please send number 3 again." Only that one, not the whole piano
:::

## Who shows them the way?

At every crossroads there's a **router**. It reads the address and passes the packet on: *that way*. If one road's closed, it takes another.

!net You=40,90 R1=140,40 R2=140,140 R3=260,90 Server=380,90 You-R1 You-R2 R1-R3 R2~R3 R3-Server 430x180 | The dashed line is broken. So the packets take the upper way.

::: Which way?
? Name the stops
= You → R1 → R3 → Server
:::

## Big and small networks

- **LAN** (local): one building. Your school.
- **WAN** (wide): towns and countries. The internet is the biggest one.

::: LAN or WAN?
? a) the printer in your classroom b) the computers of a bank with branches in Broome and Hobart
= a) LAN b) WAN
:::

## By cable, by radio, by light

**Copper cable:** electricity. **Wi-Fi:** radio waves. They get weaker through walls, and most of all through water: that's why the fish tank's in the way. **Glass fibre:** light. The fastest. The NBN uses several of these, depending on where you live.

::: Which would you choose?
? a) under the ocean b) for your tablet on the couch c) for a farm far from anything
= a) glass fibre b) Wi-Fi c) satellite (radio)
:::

## Every kind of data

Text, sound, picture: before it's packed, everything's turned into numbers. The router doesn't know whether it's carrying a joke or a heartbeat.

## Post office game

Cut a drawing into 9 pieces. Write *to, from, number of 9* on the back. Four children are routers and stand in the room. Each piece takes a different path; no one's allowed to walk. Let one piece "get lost" on purpose. How long does it take until the picture's complete? And now do it without numbers: what happens?
