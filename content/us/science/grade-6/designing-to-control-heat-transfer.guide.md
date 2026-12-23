## Keep the ice cream frozen

You have to carry ice cream home. It takes 40 minutes, and it is 90 °F outside. What would you wrap it in: foil, a wool scarf, or a plastic bag? Many people say, "Not the scarf, it's warm!" But a scarf has no heat of its own. It slows down heat in **both** directions. The scarf is a very good choice.

To design such things, you must know how thermal energy moves.

## Three ways

!draw 360 250 ; f #555555+K "M20 128H122V150Q122 160 110 160H32Q20 160 20 150Z" ; r 120 132 46 9 N+K 4 ; > 60,186 60,164 R "" 3.5 ; > 84,186 84,164 R "" 3.5 ; r 30 190 82 14 R+K 4 ; t 72 226 "conduction" 14 ; t 72 242 "they touch" 12 ; r 186 70 76 126 #e6f3fc+B 4 ; > 210,176 210,96 R "" 3.5 ; > 216,88 236,88 O "" 3 ; > 240,96 240,176 B "" 3.5 ; r 196 200 56 10 R+K 4 ; t 224 226 "convection" 14 ; t 224 242 "warm part rises" 12 ; sun 312 58 .9 ; c O 2.5 "M298 92q7 9 0 18q-7 9 0 18q7 9 0 18M320 92q7 9 0 18q-7 9 0 18q7 9 0 18" ; e 312 176 30 13 #58a85a+G ; t 314 226 "radiation" 14 ; t 314 242 "waves" 12 | A pan on a stove, water in a pot, and sunlight.

| Way | How it works | Needs matter? |
| **conduction** | fast particles bump into slower neighbors | yes, contact |
| **convection** | warm liquid or gas moves and takes the energy along | yes, it must flow |
| **radiation** | energy travels as light or infrared waves | no, even through empty space |

::: Which way?
? (a) You burn your hand on a metal slide. (b) A heater under the window warms the whole room. (c) You feel the heat of a campfire on your face, although a cool wind blows from behind you.
= (a) conduction, (b) mostly convection, (c) radiation
:::

Often two or three happen at once. A pot on a stove: conduction through the bottom, convection in the soup, and radiation from the hot sides.

## The secret of good insulators: trapped air

Air conducts heat very badly. But if it can move, it carries heat away by convection. So the trick is to **lock it up** in tiny pockets. Down jackets, foam, wool, double windows, and fur all do this. When a down jacket gets wet and flat, the pockets are gone, and it does not keep you warm any more.

| Goal | Against conduction | Against convection | Against radiation |
| slow it down | foam, wood, air pockets | lid, closed spaces | shiny surface |
| speed it up | metal, thin walls | a fan, open space | dull black surface |

## Take a thermos apart

!draw 360 260 ; r 110 40 140 196 #c9d2da+K 12 ; r 122 52 116 172 W+S 10 ; r 134 58 92 158 #e9eef2+K 8 ; r 140 84 80 128 #c98a5a- 6 ; r 128 18 104 30 #555555+K 6 ; t 180 38 "lid" 13 W ; t 180 150 "cocoa" 15 W ; - 128,120 70,96 K 1.4 ; t 52 78 "vacuum:" 13 ; t 52 94 "no air" 13 ; - 136,180 72,196 K 1.4 ; t 48 192 "shiny" 13 ; t 48 208 "wall" 13 ; - 232,30 280,30 K 1.4 ; t 316 28 "stops" 13 ; t 316 44 "warm air" 13 | Each part works against one way of heat transfer.

- **Vacuum** between two walls: no particles, so no conduction and no convection.
- **Shiny wall**: reflects radiation back into the drink.
- **Lid** of plastic: no warm air rises out.

A thermos keeps soup hot **and** lemonade cold. It does not know which one you put in.

::: Close the last gap
? Even in a very good thermos the cocoa cools down after a day. Where can the energy get out?
= Mostly through the lid and at the neck, where the two walls touch each other
:::

## Criteria, constraints, test

**Task:** Keep 200 mL of 80 °C water as hot as possible for 30 minutes. **Constraints:** at most $2, no electricity, must fit in one hand.

| Design | Temperature after 30 min | Lost | Cost |
| glass jar with lid | 49 °C | 31 °C | $1.00 |
| metal cup with lid | 46 °C | 34 °C | $1.50 |
| foam cup, no lid | 55 °C | 25 °C | $0.20 |
| foam cup with lid | 66 °C | 14 °C | $0.30 |

::: What does the lid do?
? Compare the two foam cups. How much temperature does the lid save?
66 − 55 = 11
Only the lid is different, so this is a fair comparison.
= 11 °C. The lid stops convection and evaporation.
:::

::: Can you compare them all?
? "The foam cup without a lid is better than the glass jar with a lid. So a lid does not matter." What is wrong?
Here the material and the lid are both different.
= You can judge the lid only if everything else is the same. In the foam cups it made a big difference.
:::

## Make it better, step by step

The foam cup with a lid lost 14 °C. Which way of transfer is still open?

1. **Conduction** through the wall → a second cup around it with an air gap.
2. **Radiation** → foil around the outside, shiny side showing.
3. **Convection** → a lid that closes tightly.

Change one thing per test. If the second cup brings it to 70 °C and the foil to only 71 °C, you know that the wall was the bigger problem.

## Now the opposite: get more heat in

Sometimes you want a **maximum** of transfer. A solar oven uses

- flaps of foil that send in more light (radiation in),
- a black pot that takes it in,
- a clear cover that keeps the warm air inside (convection stopped),
- newspaper in the walls (conduction slowed).

So it lets energy in by one way and blocks the exits of the other two.

::: Design decision
? For a computer chip that gets too hot, would you use a thick block of foam or a piece of metal with many thin fins and a fan?
The chip must get *rid* of energy.
= Metal with fins (conduction, large surface) and a fan (convection)
:::

## Your project

Build a box that keeps an ice cube frozen as long as possible. Use only things from the recycling bin. Weigh the ice cube before, and again after two hours. How many grams are left? Compare with an ice cube on a plate, your control. Then write: "The biggest loss was by ___, so I changed ___."
