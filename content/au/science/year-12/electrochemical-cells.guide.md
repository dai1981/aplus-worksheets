## A battery the size of a football field

In the summer of 2017 the world's largest battery at the time was connected to the grid near Jamestown in South Australia. Weeks later a coal-fired power station 1000 km away failed. The battery fed in power within 0.14 seconds, before the first turbine had even noticed. It contains no turning part. Inside there are millions of small cells in which electrons take a detour.

## The trick: separate and conduct

Zinc in copper sulfate only gets warm. If you put the two half-reactions into **two beakers**, the electrons have to go through the wire, and on the way they work for you.

!draw 360 218 ; r 20 96 120 96 L 6 ; r 220 96 120 96 L 6 ; r 62 58 20 110 S ; r 278 58 20 110 O ; - 72,58 72,24 K 3 ; - 288,58 288,24 K 3 ; - 72,24 288,24 K 3 ; o 180 24 17 W ; t 180 30 "V" 16 ; > 100,14 150,14 R ; t 124 44 "e⁻" 16 R ; f F "M108 130V84C108 68 252 68 252 84V130H234V92C234 88 126 88 126 92V130Z" ; t 180 62 "salt bridge" 13 ; t 40 82 "Zn" 15 ; t 318 82 "Cu" 15 ; t 80 186 "Zn²⁺, SO₄²⁻" 13 ; t 280 186 "Cu²⁺, SO₄²⁻" 13 ; t 80 210 "anode (−)" 14 ; t 280 210 "cathode (+)" 14 ; t 180 128 "anions ←" 13 ; t 180 146 "→ cations" 13 | The Daniell cell. Electrons outside, ions inside: a closed circuit.

| | Galvanic | Electrolytic |
| Reaction | runs by itself | is forced |
| Energy | chemical → electrical | electrical → chemical |
| Anode | oxidation, **−** | oxidation, **+** |
| Cathode | reduction, **+** | reduction, **−** |

*An ox, red cat* is always true. **Only the sign changes.**

*What is the salt bridge for?* Without it, Zn²⁺ would pile up on the left and positive ions would be missing on the right. After a split second the charge would stop the current. KNO₃ is suitable, since neither ion forms a precipitate.

## E°: one scale for all

| Half-reaction (reduction) | E° (V) |
| F₂ + 2e⁻ ⇌ 2F⁻ | +2.87 |
| Cl₂ + 2e⁻ ⇌ 2Cl⁻ | +1.36 |
| O₂ + 4H⁺ + 4e⁻ ⇌ 2H₂O | +1.23 |
| Ag⁺ + e⁻ ⇌ Ag | +0.80 |
| Cu²⁺ + 2e⁻ ⇌ Cu | +0.34 |
| 2H⁺ + 2e⁻ ⇌ H₂ | **0** |
| Fe²⁺ + 2e⁻ ⇌ Fe | −0.44 |
| Zn²⁺ + 2e⁻ ⇌ Zn | −0.76 |
| 2H₂O + 2e⁻ ⇌ H₂ + 2OH⁻ | −0.83 |
| Al³⁺ + 3e⁻ ⇌ Al | −1.66 |
| Li⁺ + e⁻ ⇌ Li | −3.04 |

> **E°cell = E°(cathode) − E°(anode)**. Positive → spontaneous. *Never* multiply E° when you multiply the equation.

::: Complete cell
? Silver and zinc half-cells. Voltage? Overall equation? Which electrode gets heavier?
0.80 − (−0.76) = 1.56 V
2Ag⁺ + Zn → 2Ag + Zn²⁺
= 1.56 V; silver grows, zinc shrinks. E°(Ag) stays 0.80 although the equation was doubled
:::

::: Diagonal rule
? Can you keep a solution of Fe³⁺ (Fe³⁺ + e⁻ ⇌ Fe²⁺: +0.77) in a copper container?
Oxidising agent top left, reducing agent bottom right: 0.77 − 0.34 = +0.43
= No, the copper dissolves. (Circuit boards used to be etched exactly like this)
:::

*Predictions fail if* the conditions aren't standard (1 mol/L, 100 kPa, 25 °C) or the reaction is too **slow**. Aluminium pots don't dissolve in water: the oxide layer prevents it.

## Electrolysis: who gets their turn?

**Molten:** only the salt's own ions. **In solution** water competes.

- Cathode: the *more positive* E° is reduced first.
- Anode: the *more negative* one is oxidised first, but in concentrated chloride Cl₂ forms rather than O₂ (*overpotential*).

::: Salt solution and salt melt
? What forms with NaCl(l), concentrated NaCl(aq), CuSO₄(aq) with graphite, CuSO₄(aq) with *copper* anode?
Melt: Na, Cl₂. Brine: H₂ + OH⁻, Cl₂.
Copper sulfate with graphite: Cu, O₂.
= With a copper anode: it dissolves itself, pure Cu settles on the cathode. This is **electrorefining**: Townsville produces copper of 99.995%. Silver and gold remain as *anode slime* and pay part of the bill
:::

### Faraday

> **Q = It**, **n(e⁻) = Q ÷ F**, F = 96 500 C/mol

::: Aluminium
? Al³⁺ + 3e⁻ → Al. A cell in the smelter at Tomago runs on 180 000 A. How much Al per day, at 94% efficiency? How much energy per kg at 4.3 V?
Q = 180 000 × 86 400 = 1.555 × 10¹⁰ C → 1.612 × 10⁵ mol e⁻ → ÷ 3 = 5.37 × 10⁴ mol
× 27.0 g × 0.94 = about 1.36 × 10⁶ g
E = 4.3 × 1.555 × 10¹⁰ = 6.69 × 10¹⁰ J ÷ 1360 kg
= About 1.36 t; about 49 MJ or 13.7 kWh per kg. Tomago alone uses about a tenth of the electricity of NSW. *Recycling* needs 5% of it
:::

::: Silver plating
? A spoon is to receive 0.50 g of silver (107.9) with 0.25 A. How long?
n = 0.50 ÷ 107.9 = 4.63 × 10⁻³ mol → × 96 500 = 447 C
447 ÷ 0.25
= About 1790 s, half an hour. The spoon is the **cathode**
:::

## Batteries

| | Voltage | Rechargeable | Strength, weakness |
| zinc–carbon, alkaline | 1.5 | no | cheap |
| lead–acid | 2.0 (× 6) | yes | robust, heavy |
| **lithium-ion** | 3.7 | yes | light; danger of fire |
| zinc–bromine flow | 1.8 | yes | large tanks, long life |
| **H₂–O₂ fuel cell** | 1.2 | refuel | only water; H₂ is expensive |

**Li-ion:** Li⁺ wander between the layers of graphite and a metal oxide, like commuters. Nothing is dissolved, nothing plated, hence thousands of cycles. Western Australia supplies about a third of the world's lithium, most of it from one mine: *Greenbushes*.

**The vanadium flow battery** was developed by *Maria Skyllas-Kazacos* and her team at UNSW in the mid-1980s, with vanadium on *both* sides: V²⁺/V³⁺ and VO²⁺/VO₂⁺. As both tanks contain the same element, leaks between them do no lasting harm.

::: Fuel cell or petrol?
? The fuel cell reaches 55% efficiency, an engine 30%. But making the hydrogen by electrolysis loses 30%, compressing it 10%. Chain for hydrogen? For a battery car (90% charging, 90% motor)?
0.70 × 0.90 × 0.55 = about 0.35
0.90 × 0.90 = 0.81
= 35% against 81%. For cars the battery wins. For ships, steel and fertiliser weight, range and chemistry count, and hydrogen may be better
:::

## Traps for the last week before the exam

- "The anode is always negative."
- "Electrons flow through the salt bridge." *Ions* do.
- E° added instead of subtracted, *and* turned round as well.
- ÷ 3 forgotten for Al³⁺.
- "The battery stores electrons." It stores reactive *substances*.

## Build and test

Measure the voltage of all six pairs of four metals (Mg, Zn, Fe, Cu) with filter paper soaked in KNO₃ between drops of their salts. Fill in a table. Test whether the values *add up*: V(Mg–Cu) = V(Mg–Zn) + V(Zn–Cu)? Compare with E°. Where is the deviation largest, and why just there? (Tip: rub the magnesium with sandpaper and measure again.)
