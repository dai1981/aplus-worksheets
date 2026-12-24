## A rescue call

"I’ve twisted my ankle. I’m at **grid reference 384 527**." If you say that, the helicopter finds you within 100 metres. If you mix up the two halves it’ll be looking on another mountain.

!draw 330 300 ; r 50 20 240 240 W+K 2 ; - 74,20 74,260 S 1 ; - 98,20 98,260 S 1 ; - 122,20 122,260 S 1 ; - 146,20 146,260 S 1 ; - 170,20 170,260 S 1 ; - 194,20 194,260 S 1 ; - 218,20 218,260 S 1 ; - 242,20 242,260 S 1 ; - 266,20 266,260 S 1 ; - 50,44 290,44 S 1 ; - 50,68 290,68 S 1 ; - 50,92 290,92 S 1 ; - 50,116 290,116 S 1 ; - 50,140 290,140 S 1 ; - 50,164 290,164 S 1 ; - 50,188 290,188 S 1 ; - 50,212 290,212 S 1 ; - 50,236 290,236 S 1 ; - 146,260 146,92 R 3 ; - 50,92 146,92 R 3 ; o 146 92 7 R ; t 50 284 "38" 16 ; t 290 284 "39" 16 ; t 32 264 "52" 16 ; t 32 26 "53" 16 ; t 146 284 "4 tenths" 13 R ; t 95 84 "7 tenths" 13 R | Square 3852, with ten steps drawn in. On the real map you have to imagine them.

::: Step by step
Along: line 38, then 4 tenths → 384
Up: line 52, then 7 tenths → 527
= 384527. Full version with letters, for example **SH** 384 527: there are many such squares in Britain, and the letters say which one
:::

::: Find the error: "Youth hostel at 38.4, 52.7"
= Right place, wrong way of writing it: no points, no comma
:::

## Contours: read the shape of the hill

!draw 440 270 ; e 120 80 100 62 W+N 2 ; e 100 80 70 46 W+N 2 ; e 84 80 44 30 W+N 2 ; e 70 80 20 14 W+N 2 ; t 212 48 "50" 12 N ; t 160 48 "100" 12 N ; t 120 62 "150" 12 N ; t 70 85 "200" 12 N ; ~ 10,80 235,80 K 1 ; t 14 74 "A" 14 ; t 228 74 "B" 14 ; f H "M20 250 L30 220 L40 195 L52 175 L70 162 L90 172 L126 200 L168 225 L220 250 Z" ; t 24 266 "A" 14 ; t 222 266 "B" 14 ; t 330 70 "map, from above" 14 ; t 330 200 "from the side" 14 ; t 330 222 "(cross-section)" 13 | On the left the lines are close together: steep. On the right they are far apart: a walk with a pushchair.

::: How do you draw a cross-section?
1. Lay a strip of paper along A–B
2. Mark every contour, and write its height on it
3. Move the strip to graph paper, put a dot at the right height above each mark
4. Join the dots with a smooth curve
= Never with a ruler: hills have no corners
:::

::: What is hidden in contours?
? V-shape pointing *uphill* – V-shape pointing *downhill* – circles – lines on top of each other
= valley with a stream – ridge or spur – hilltop – cliff
:::

## How far, how steep?

::: 1:25,000 (Explorer). Path on the map: 13 cm
4 cm is 1 km.
13 ÷ 4 = 3.25
= 3.25 km
:::

::: How long will it take?
? 3.25 km, and 400 m uphill. *Naismith’s rule*: 5 km an hour, plus 1 hour for every 600 m up.
3.25 ÷ 5 = 0.65 h, or 39 minutes
400 ÷ 600 × 60 = 40 minutes
= About 80 minutes. The climb takes as long as the walking!
:::

::: Gradient
? A road rises 50 m over 400 m.
50 ÷ 400 = 1/8
= 1 in 8, or 12.5%. On the OS map: one arrow is steeper than 1 in 7, two arrows steeper than 1 in 5
:::

## Paper or phone?

| | Paper map | GPS/phone |
| battery empty | works | nothing |
| shows where you are | no | yes |
| whole picture | yes | tiny window |
| layers (rain, traffic) | no | yes: that’s **GIS** |

::: What is GIS good for?
? A supermarket is looking for a place; the fire brigade is planning its stations.
= You lay maps on top of each other: people, roads, prices, floods. *Where do all the conditions match?*
:::

::: Detective work on any OS map
? You see: *Mill Lane*, a weir, a dismantled railway, "Priory (rems of)", contour lines far apart. Tell the story of the place.
= A river that drove a mill, monks in the Middle Ages, a railway line that was closed (many went after 1963), flat land. A map is a history book as well
:::
