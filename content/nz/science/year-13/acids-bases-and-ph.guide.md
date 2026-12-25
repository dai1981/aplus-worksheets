## Two bottles, one number apart

Bottle A: 0.10 mol L⁻¹ hydrochloric acid, pH 1.0. Bottle B: 0.10 mol L⁻¹ ethanoic acid, pH 2.9. Same amount of acid in each litre. Yet A holds about *eighty* times as many free H₃O⁺. Everything on this page grows out of that difference. It is also the core of **AS 91392**, *equilibrium principles in aqueous systems*.

## Start every problem the same way

1. Which species did I *put in*?
2. Which are there *after* the reaction with water? List them in order of concentration.
3. Which expression fits: strong, weak, buffer or salt?

| In the beaker | Species, most to least | pH from |
| HCl | H₂O, H₃O⁺ = Cl⁻, OH⁻ | c directly |
| CH₃COOH | H₂O, CH₃COOH, H₃O⁺ ≈ CH₃COO⁻, OH⁻ | √(Kₐ × c) |
| CH₃COOH + CH₃COONa | H₂O, both, Na⁺ … | buffer equation |
| CH₃COONa | H₂O, Na⁺, CH₃COO⁻, OH⁻ ≈ CH₃COOH, H₃O⁺ | it is a weak **base** |

## Weak acids: where the root comes from

CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺

> Kₐ = {[CH₃COO⁻][H₃O⁺] // [CH₃COOH]}

For every H₃O⁺ there is one CH₃COO⁻, so the top is [H₃O⁺]². Hardly any acid has split up, so the bottom is still about c. That gives [H₃O⁺]² = Kₐ × c.

::: Bottle B
? c = 0.10, Kₐ = 1.74 × 10⁻⁵
Kₐ × c = 1.74 × 10⁻⁶
The root is about 1.32 × 10⁻³
= pH about 2.88. And 1.3 % of the acid has split, so the shortcut was fair (it should stay under 5 %)
:::

**pKₐ** = −log Kₐ. Small pKₐ = stronger acid. *Conductivity* tells you the same story: it depends on how many *ions* there are, not on how many molecules.

For a weak base such as NH₃: go through its partner. [H₃O⁺] = √(Kₐ × K_w ÷ c) with Kₐ of NH₄⁺.

## Buffers: a sponge with two sides

A weak acid *and* its conjugate base, both in good supply.

- Add H₃O⁺ → CH₃COO⁻ takes it up.
- Add OH⁻ → CH₃COOH gives a proton.

> pH = pKₐ + log {[base] // [acid]}

::: Mix one
? 0.15 mol L⁻¹ nitrite and 0.50 mol L⁻¹ nitrous acid, pKₐ 3.40
log (0.15 ÷ 0.50) = log 0.30, about −0.52
3.40 − 0.52
= pH 2.88
:::

It works best between pKₐ − 1 and pKₐ + 1. In your blood the pair H₂CO₃/HCO₃⁻ holds the pH at 7.4. At 7.0 or 7.8 you would die.

**The sea has the same buffer.** Every two months since 1998 a research boat from Otago has sampled the same line of ocean, the *Munida transect*. CO₂ goes up, pH goes down, by about 0.02 in ten years. That sounds tiny. But the log scale hides it: since 1800 [H₃O⁺] in the sea has risen by about 30 %. And as H₃O⁺ takes carbonate away, pāua and mussel larvae find it harder to build shells.

## The titration curve, five stations

!draw 460 250 ; > 50,220 440,220 K "" ; > 50,220 50,16 K "" ; c B 4 "M50 184 C 66 160 90 156 160 146 C 206 140 228 134 236 110 L 242 56 C 250 40 310 36 420 32" ; o 50 184 6 R ; o 146 148 6 R ; o 239 86 6 R ; o 360 34 6 R ; t 72 192 "1" 15 ; t 146 134 "2" 15 ; t 256 92 "3" 15 ; t 360 54 "4" 15 ; t 30 26 "pH" 14 ; t 300 242 "NaOH added" 14 ; ~ 50,120 236,120 S 2 ; t 104 114 "pH 7" 13 | A weak acid in the flask, a strong base from the burette.

| Station | What is there | How |
| 1 start | weak acid | √(Kₐc) |
| 2 **half-way** | equal acid and base | **pH = pKₐ** |
| around 2 | buffer | curve is flat |
| 3 **equivalence** | only CH₃COO⁻ (and Na⁺) | above 7! |
| 4 beyond | extra OH⁻ | c(OH⁻) left over ÷ total volume |

::: Station 3
? 20.0 mL of 0.100 mol L⁻¹ ethanoic acid with 0.100 mol L⁻¹ NaOH. pH at equivalence?
20.0 mL needed, total 40.0 mL: [CH₃COO⁻] = 0.0500
[H₃O⁺] = √(1.74 × 10⁻⁵ × 1.00 × 10⁻¹⁴ ÷ 0.0500), about 1.87 × 10⁻⁹
= pH about 8.73
:::

*Do not forget the new volume!* It is the most common slip of all.

**Indicator**: its pKₐ must lie on the steep part. Here phenolphthalein (about 9.3), not methyl orange (3.7).

## Will a solid fall out?

Same standard, same thinking: Q against K_s. Q > K_s → precipitate. Add a **common ion** and less dissolves. Add acid to a carbonate or hydroxide and more dissolves, since H₃O⁺ takes CO₃²⁻ or OH⁻ away and the equilibrium follows.

## Lost marks

- "Neutral = pH 7." Only at 25 °C. Neutral means [H₃O⁺] = [OH⁻].
- "At the equivalence point pH is 7." Only strong with strong.
- species forgotten: water is there as well.

## For families

A glass of water and a glass of milk. Drip in lemon juice, count the drops until red-cabbage water changes colour. Milk holds out much longer. It is a buffer.
