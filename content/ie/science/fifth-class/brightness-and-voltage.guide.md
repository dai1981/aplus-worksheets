## A torch on its last legs

You are camping in Glenveagh. The torch gets yellow, then orange, then just a red glow. The bulb is fine. The cells are nearly flat. Their **voltage** has gone down, and so they push less.

Voltage is the push that drives the current round. We measure it in volts (V).

| Source | Volts |
| button cell | 3 |
| AA cell | 1.5 |
| phone battery | about 3.7 |
| car battery | 12 |
| Luas wire | 750 |
| socket at home | 230 |
| big ESB line | up to 400,000 |

Work with 1.5 to 4.5 V in school. Never with the last three!

## Add cells

In a row, with plus to minus, the volts add up.

::: How many cells?
? A radio needs 6 V. How many AA cells go in?
6 ÷ 1.5 = 4
= 4 cells
:::

::: One is the wrong way round
? Three 1.5 V cells are in a torch. By mistake one is turned round. How many volts are left?
Two push one way: 3 V. One pushes back: 1.5 V.
3 − 1.5 = 1.5
= Only 1.5 V. The bulb hardly glows. Check the + sign!
:::

## Add lamps

One loop, one battery, more lamps: they must **share** the push.

| Cells | Lamps | Each lamp gets | It looks |
| 1 | 1 | 1.5 V | normal |
| 2 | 1 | 3 V | very bright |
| 1 | 2 | 0.75 V | dim |
| 2 | 2 | 1.5 V | normal |

Look at the first and the last row. Twice the cells *and* twice the lamps: the same brightness as at the start. (That is so if the lamps are all alike.)

## Too much

::: Pop!
? A bulb says "2.5 V" on its neck. Jack puts 6 cells in his circuit. What will he see?
6 × 1.5 = 9 V, much more than 2.5
= A flash, and then nothing. The thin wire inside melts, and the loop is broken for good.
:::

## Two ways to join lamps

In **one loop**, if one lamp goes, all go dark. Old Christmas lights were like that, and somebody spent the evening on a ladder looking for the bad one. If each lamp has its **own branch**, each one gets the full push and works on its own. The lights in your house are wired like that. Turn off the bathroom, and the kitchen stays lit.

!draw 360 160 ; r 20 30 130 90 #ffffff00+K 0 ; o 55 30 13 Y+K ; o 115 30 13 Y+K ; t 85 142 "one loop: dim" 13 ; r 210 30 60 90 #ffffff00+K 0 ; r 270 30 60 90 #ffffff00+K 0 ; o 270 76 13 Y+K ; o 330 76 13 Y+K ; t 270 142 "branches: bright" 13 ; r 76 112 6 16 K- ; r 88 116 4 8 K- ; r 206 66 9 16 K- | Two lamps, one cell, two results

## Measure it

"Brighter" is an opinion. A light sensor on a phone gives a number.

!graph 100 500 1_cell:60 2_cells:190 3_cells:410 | Light sensor in lux, 10 cm from the lamp

Three cells gave far more than three times the light of one. The hotter the wire, the whiter and brighter it glows.

## Try it yourself: fruit power

Push a zinc nail and a clean copper coin or wire into a lemon, or a potato. That gives about 0.9 V. One will not light anything. Join four in a row, zinc to copper, and a small red LED will glow in a dark room. Do not eat the fruit afterwards.

## At home

Collect flat batteries in a box. Any shop that sells batteries in Ireland must take the old ones back for free. In them there are metals such as zinc, manganese and sometimes lithium, too good for the bin and dangerous in a fire. Tape over the ends of lithium ones first.
