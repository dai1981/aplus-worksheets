## Wiring up the marae

The marae trust gets fibre. There is a wharenui, a wharekai, an office and, for the big hui, two hundred guests with phones. Where does what go? Whoever plans this needs to know what each box does and what happens when one of them fails.

## The boxes

| Box | Job | Where at the marae |
| router | joins your network to the internet | office |
| switch | joins the cables inside | office |
| access point | Wi-Fi | one in each building |
| NIC | the network card in each device | in every laptop |

::: Two hundred guests
? The line brings 500 Mb/s. All 200 watch a video at 4 Mb/s. Is that enough?
= 800 Mb/s would be needed, so no: about 2.5 each. Bandwidth is **shared**
? What do you suggest?
= A limit for guests, a separate network for the office, and a sign that says *kōrero first*
:::

## LAN and WAN

A **LAN** is on your own ground, with your own cables. For a **WAN** you use lines that belong to somebody else. When three marae join their offices into one network across the harbour, it becomes a WAN, however small each of them is.

## Star or mesh?

!net Office=90,100,Switch A=30,40 B=150,40 C=30,160 D=150,160 Office-A Office-B Office-C Office-D W=270,40 X=390,40 Y=270,160 Z=390,160 W-X W-Y X-Z Y-Z W-Z 430x200 | A star, and a partial mesh

::: Something fails
? In the star, the cable to B breaks. Then the switch breaks.
= Only B is off. Then everything is off
? In the mesh, the line W–Z breaks. How do W and Z talk now?
= By X or by Y. In a partial mesh, not everybody is joined to everybody, but there is always a second way
:::

::: Count
? A full mesh of 6 needs how many lines? A star with 6 devices?
= 6 × 5 ÷ 2 = 15. And 6
:::

## Client–server or peer-to-peer?

| | Client–server | Peer-to-peer |
| who has the files | one server | everybody has some |
| backup | in one place | each for themselves |
| if one breaks | the server: bad | hardly matters |
| cost | server and somebody who looks after it | next to nothing |

::: What fits?
? *A school with 900 students. Three friends who swap music they have made. A clinic.*
= Client–server: accounts and rights from one place. Peer-to-peer. Client–server: who sees which file has to be controlled
:::

## What makes it slow?

- too many at once,
- thick walls, corrugated iron and microwaves in the way of the Wi-Fi,
- an old cable or an old switch in between: **the slowest part sets the pace**,
- distance.

::: The bottleneck
? Fibre 900 Mb/s, switch 100 Mb/s, laptop 600 Mb/s. How fast can it be?
= At most 100. Paying for faster fibre would be money thrown away
:::

## Name and place

A web page lives on a server that somebody looks after: **hosting**. The **domain name** is only the sign on the door, and you rent it by the year. **DNS** knows which sign belongs to which address.

::: The move
? The marae changes its hosting company. Do people have to learn a new address?
= No. Only the entry in the DNS is changed. The name stays
:::

## At home

Draw a floor plan and measure the Wi-Fi in each room (any free app shows it in dBm; −50 is very good, −80 is weak). Move the router away from the microwave and the fish tank, and measure again. That is a real investigation, with numbers before and after.

## Try it yourself

Make a plan for the marae: which boxes, how many, where, and what it says in the budget if there is money for only two access points. Give a reason for each choice that somebody can understand who has never heard the word *topology*.
