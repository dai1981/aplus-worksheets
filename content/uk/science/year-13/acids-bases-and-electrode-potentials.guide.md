## Which formula? Ask what is in the beaker

| In the beaker | Way to [H⁺] |
| strong acid | the concentration itself |
| strong base | Kw ÷ [OH⁻] |
| weak acid alone | √(Ka × c) |
| weak acid **and** its salt (buffer) | Ka × [HA] ÷ [A⁻] |
| acid + base mixed | first *moles left over*, then one of the lines above |

::: The last line in action
? 30.0 cm³ of 0.200 mol dm⁻³ HCl + 20.0 cm³ of 0.250 mol dm⁻³ NaOH.
0.0300 × 0.200 = 0.006
0.0200 × 0.250 = 0.005
0.006 − 0.005 = 0.001 mol of H⁺ in 50.0 cm³
0.001 ÷ 0.0500 = 0.02
= [H⁺] = 0.0200 mol dm⁻³, pH 1.70. Divide by the *total* volume
:::

pH always with **two decimal places**.

::: Neutral, but not 7
? Pure water at 50 °C: Kw = 5.48 × 10⁻¹⁴. What is the pH? Is it acidic?
√(5.48 × 10⁻¹⁴) = 2.34 × 10⁻⁷
= 6.63. It is still neutral: [H⁺] = [OH⁻]. Splitting water is endothermic, so there is more of both when it is hot
:::

## Weak acids: two assumptions

HA ⇌ H⁺ + A⁻, Ka = [H⁺][A⁻] ÷ [HA]

1. [H⁺] = [A⁻] (hardly any H⁺ comes from water)
2. [HA] at equilibrium = [HA] at the start (hardly any is split)

::: Derive it
? How does [H⁺] = √(Ka × c) come out of that?
Ka = [H⁺][H⁺] ÷ c
[H⁺]² = Ka × c
= Take the root. If more than about 5% is split, the second assumption is no longer good
:::

::: Vinegar
? c = 0.80 mol dm⁻³, Ka = 1.74 × 10⁻⁵.
0.80 × 1.74 × 10⁻⁵ = 1.392 × 10⁻⁵
√ gives 3.73 × 10⁻³
= pH 2.43. Only 0.5% of the molecules are split
:::

## Titration curves

!draw 440 220 ; - 40,186 420,186 K 2 ; - 40,186 40,14 K 2 ; r 41 73 375 26 #f3c6da ; c B 4 "M40 152C70 138 100 130 148 126C200 122 240 118 254 104C262 90 258 50 270 40C290 32 340 30 410 29" ; o 148 126 5 R ; o 258 78 5 R ; - 148,126 148,186 R 1 ; - 258,78 258,186 R 1 ; t 148 202 "12.5" 13 ; t 258 202 "25" 13 ; t 360 202 "cm³ of NaOH" 13 ; t 24 24 "pH" 13 ; t 26 130 "4.8" 12 ; t 26 82 "8.7" 12 ; t 346 90 "phenolphthalein" 13 ; t 92 118 "pH = pKa" 13 | Ethanoic acid (25 cm³) with NaOH of the same concentration.

::: Read three things
? a) What is special at 12.5 cm³? b) Where is the equivalence point? c) Methyl orange (3–5) or phenolphthalein (8–10)?
= a) Half neutralised: [HA] = [A⁻], so **pH = pKa** = 4.76. b) At 25 cm³, pH about 8.7, *above* 7, because ethanoate is a weak base. c) Phenolphthalein: its range lies in the steep part
:::

Weak acid + weak base: no steep part, so no indicator is any good.

## Buffers

A buffer holds a **reserve on both sides**: HA catches OH⁻, A⁻ catches H⁺.

::: Before and after
? 1.00 dm³ with 0.200 mol HA and 0.200 mol A⁻, pKa 4.76. Add 0.010 mol of HCl. New pH?
A⁻: 0.200 − 0.010 = 0.190
HA: 0.200 + 0.010 = 0.210
[H⁺] = 1.74 × 10⁻⁵ × 0.210 ÷ 0.190 = 1.92 × 10⁻⁵
= 4.72. In pure water it would have been 2.00
:::

::: In your blood
? pH 7.35 to 7.45, and outside 6.8 to 7.8 you die. Which pair does it?
= H₂CO₃ / HCO₃⁻. Lungs and kidneys refill both sides
:::

## Electrode potentials

**Conditions:** 298 K, 100 kPa, 1.00 mol dm⁻³ of the ions. Measured against hydrogen, which is 0 *by agreement*. Salt bridge: lets ions move, must not react (KNO₃). High-resistance voltmeter: so that no current flows.

| Half-equation | E° (V) |
| MnO₄⁻ + 8H⁺ + 5e⁻ ⇌ Mn²⁺ + 4H₂O | +1.51 |
| Cl₂ + 2e⁻ ⇌ 2Cl⁻ | +1.36 |
| O₂ + 4H⁺ + 4e⁻ ⇌ 2H₂O | +1.23 |
| Fe³⁺ + e⁻ ⇌ Fe²⁺ | +0.77 |
| I₂ + 2e⁻ ⇌ 2I⁻ | +0.54 |
| Fe²⁺ + 2e⁻ ⇌ Fe | −0.44 |
| Zn²⁺ + 2e⁻ ⇌ Zn | −0.76 |

**Best oxidising agent:** top left. **Best reducing agent:** bottom right.

::: Why not HCl in a manganate titration?
= MnO₄⁻ (+1.51) would oxidise Cl⁻ (+1.36): the e.m.f. is +0.15 V, so it is feasible. You would use too much, and poisonous chlorine would escape. Take sulfuric acid
:::

::: Can iron(III) oxidise iodide?
0.77 − 0.54 = 0.23
= Yes: 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂
:::

::: "Feasible", but nothing happens
? Give two reasons.
= High activation energy (slow). Or not standard conditions
:::

**Cell diagram:** Zn(s) | Zn²⁺(aq) ‖ Fe³⁺(aq), Fe²⁺(aq) | Pt(s). The most oxidised form is next to the salt bridge. Platinum, where there is no metal in the couple.

## Oxford, 1980

In the Inorganic Chemistry Laboratory in South Parks Road **John Goodenough** and his team found that lithium ions slip in and out of layers of **cobalt oxide**: 4 V instead of 2. Oxford University did not want to pay for the patent. A Japanese company built it into the first battery of this kind that was sold, in 1991. A plaque hangs on the building. In 2019, at the age of 97, he became the oldest person ever to get a Nobel Prize.

::: Your phone
? Negative: Li → Li⁺ + e⁻ (−3.0 V). Positive: Li⁺ + CoO₂ + e⁻ → Li⁺[CoO₂]⁻ (+0.6 V).
0.6 − (−3.0) = 3.6
= 3.6 V. On charging both run backwards. Why no water in it? Lithium would react with it
:::
