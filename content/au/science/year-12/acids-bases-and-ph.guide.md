## Two drops and nothing happens

Put two drops of acid into a glass of pure water: the pH drops from 7 to 3. Put two drops into the same amount of blood: 7.40 becomes 7.39. If it became 7.0, you would be dead. What protects your blood is an equilibrium with two hands: one catches acid, the other one base. To understand it, we have to go through conjugate pairs, Kₐ and logarithms.

## Conjugate pairs

> acid ⇌ H⁺ + conjugate base. They differ by exactly **one H⁺**.

::: Find the pairs
? HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺ and HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻. What is HCO₃⁻ in each?
First it gives, then it takes.
= Acid, then base: **amphiprotic**. Its solution has a pH of about 8.3, because the second reaction wins
:::

*The stronger the acid, the weaker its conjugate base.* Cl⁻ (from HCl) does nothing in water. CH₃COO⁻ (from a weak acid) makes it slightly alkaline. This is how you predict the **pH of salts**:

| Salt of | pH | Example |
| strong acid + strong base | 7 | NaCl |
| weak acid + strong base | > 7 | NaCH₃COO, Na₂CO₃ |
| strong acid + weak base | < 7 | NH₄Cl |

## Water and Kw

> Kw = [H₃O⁺][OH⁻] = 1.0 × 10⁻¹⁴ *at 25 °C*

::: Is warm water acidic?
? At 60 °C Kw = 9.6 × 10⁻¹⁴. What is the pH of pure water?
[H₃O⁺] = √(9.6 × 10⁻¹⁴) = 3.1 × 10⁻⁷
pH = about 6.5
= pH 6.5, and still *neutral*: [H₃O⁺] = [OH⁻]. "Neutral = 7" is only true at 25 °C
:::

## Strong, weak: two ways to calculate

| | Strong | Weak |
| [H₃O⁺] | = c (monoprotic) | ≈ **√(Kₐ × c)** |
| Assumption | complete | hardly any of it ionises (under 5%) |

::: Vinegar
? Ethanoic acid, 0.80 mol/L, Kₐ = 1.8 × 10⁻⁵. pH? Degree of ionisation? Check the assumption.
√(1.8 × 10⁻⁵ × 0.80) = √(1.44 × 10⁻⁵) = 3.8 × 10⁻³
pH = about 2.42
3.8 × 10⁻³ ÷ 0.80
= 2.42; about 0.47%. Far below 5% ✓. *Dilution* increases the degree of ionisation, but lowers [H₃O⁺]
:::

::: Kₐ from a measurement
? 0.10 mol/L of an unknown acid has pH 2.70. Kₐ? pKₐ?
[H₃O⁺] = 10⁻²·⁷⁰ = 2.0 × 10⁻³
Kₐ = (2.0 × 10⁻³)² ÷ (0.10 − 0.002)
= About 4.1 × 10⁻⁵, pKₐ about 4.4. *Small pKₐ = stronger acid*
:::

::: Weak base
? Ammonia, 0.20 mol/L, K_b = 1.8 × 10⁻⁵. pH?
[OH⁻] = √(3.6 × 10⁻⁶) = 1.9 × 10⁻³ → pOH = about 2.72
14 − 2.72
= About 11.28. And: Kₐ × K_b = Kw for a conjugate pair
:::

## Buffers

A weak acid **and** its conjugate base in similar amounts.

- H₃O⁺ comes in: A⁻ + H₃O⁺ → HA + H₂O
- OH⁻ comes in: HA + OH⁻ → A⁻ + H₂O

> **pH = pKₐ + log₁₀([A⁻] ÷ [HA])**; range: pKₐ ± 1; best capacity at pH = pKₐ

::: The proof
? 1.0 L of buffer: 0.10 mol HA, 0.10 mol A⁻, pKₐ = 4.76. Add 0.010 mol HCl. pH before and after? And in 1.0 L of water?
Before: 4.76
After: A⁻ 0.090, HA 0.110: 4.76 + log(0.818) = 4.76 − 0.09
= 4.67. Water: from 7.0 to 2.0! *Set up the change in moles first*, then use the equation
:::

**Blood:** CO₂ + 2H₂O ⇌ H₃O⁺ + HCO₃⁻. If you hold your breath, CO₂ rises → pH falls → you *have to* breathe. In a panic attack someone breathes off too much CO₂: pH rises, fingers tingle.

**Honey** from *Leptospermum* (manuka, jelly bush) has a pH of about 4, besides sugar and methylglyoxal: bad for bacteria. It's used in wound dressings.

## Titration

!draw 360 214 ; - 46,186 344,186 K 3 ; - 46,186 46,12 K 3 ; c R 4 "M46 170C120 166 170 160 188 140C196 120 196 60 204 44C216 30 270 28 336 26" ; c B 4 "M46 144C70 124 120 118 160 112C186 106 194 90 198 66C204 40 260 30 336 28" ; ~ 46,102 200,102 S 2 ; o 120 117 6 B ; t 24 190 "0" 13 ; t 24 106 "7" 13 ; t 24 20 "14" 13 ; t 116 156 "strong acid" 13 R ; t 106 88 "weak acid" 13 B ; t 262 106 "half-way point:" 13 ; t 262 122 "pH = pKₐ" 14 B ; t 262 60 "equivalence" 13 ; t 196 206 "volume of NaOH" 13 ; t 78 12 "pH" 14 | Equal concentrations: the same volume to the equivalence point, but the weak acid starts higher, has a flat *buffer region*, and ends above 7.

| Titration | pH at equivalence | Indicator |
| strong + strong | 7 | nearly any |
| weak acid + strong base | about 8–9 | **phenolphthalein** (8.3–10) |
| strong acid + weak base | about 5 | **methyl orange** (3.1–4.4) or methyl red |
| weak + weak | – | none: no steep section |

*Equivalence point* = moles match. *End point* = the colour changes. The art is to make them coincide.

::: Back titration: an eggshell
? 0.500 g of shell of an emu egg + 50.0 mL of 0.250 mol/L HCl. The remaining acid needs 27.4 mL of 0.100 mol/L NaOH. CaCO₃ (100.1) in per cent?
HCl at the start: 0.0125 mol. Left: 0.00274 mol. Used: 0.00976 mol
CaCO₃: ÷ 2 = 0.00488 mol × 100.1 = 0.4885 g
÷ 0.500
= 97.7%. Back titration for solids that dissolve slowly
:::

**Technique:** rinse the burette with *the solution*, the pipette with *the solution*, the conical flask only with *water*. A drop at the tip and an air bubble are the classic errors. Repeat until three titres agree within 0.10 mL.

::: What goes wrong if...
? ...the burette with NaOH was rinsed only with water? c(acid) comes out too large or too small?
NaOH is diluted → more volume needed.
= Too large. Always argue in three steps: what changes → titre → result
:::

## Black or red ground: bush chemistry

Near the coast of Queensland and NSW lie *acid sulfate soils*. As long as they are wet, pyrite sleeps in them. If they are drained: 4FeS₂ + 15O₂ + 14H₂O → 4Fe(OH)₃ + 8H₂SO₄. Rivers with pH 3 and dead fish were the result on the Tweed in 1987. Remedy: let the tide back in. Sea water contains the buffer HCO₃⁻.

## Popular slips

- pH of 10⁻⁹ mol/L HCl = 9? *No*, just under 7.
- "A buffer keeps the pH constant." It *resists*. Capacity is limited.
- Forgetting the factor 2 for H₂SO₄ or Ba(OH)₂.
- Decimal places in the pH = significant figures of the concentration.

## Practical project

Determine the acid in five juices or wines by titration with 0.10 mol/L NaOH (as citric acid, triprotic, 192 g/mol). For red ones use a pH meter: why? Draw the curve of one of them, find the half-way points and compare them with the tabulated pKₐ (3.1; 4.8; 6.4). Why do you see only *one* jump instead of three?
