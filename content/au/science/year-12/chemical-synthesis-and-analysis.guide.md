## A molecule is a crime scene

You are given a colourless liquid and a question: *What is it?* In 1900 you'd have needed a year. Today it takes an afternoon and three printouts. One tells you how heavy the molecule is, one tells you which bonds it has, one how the hydrogens sit. None of them is enough on its own. This guide first explains how chemists *make* substances, and then how they *prove* that they've got the right one.

## Two measures of success

> **% yield = actual ÷ theoretical × 100**: *How well did we work?*
> **atom economy = M(desired product) ÷ M(all products) × 100**: *How good is the idea?*

::: Two routes to ethanol
? a) C₂H₄ + H₂O → C₂H₅OH, 95% overall. b) C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂, 90%. Atom economies? Which is greener?
a) 100%
b) 2 × 46 ÷ (2 × 46 + 2 × 44) = 92 ÷ 180 = about 51%
= Numbers alone: a). But ethene comes from oil and needs 300 °C and 65 atm. Sugar grows again and yeast works at 35 °C. **Green means more than one number**
:::

::: Ibuprofen
? The old process: 6 steps, atom economy 40%. The new one: 3 steps, 77% (99% with recovered by-product). For 1000 t of product, how much waste arises in each case?
1000 ÷ 0.40 − 1000 = 1500 t
1000 ÷ 0.77 − 1000
= 1500 t against about 300 t, *year after year*
:::

**Principles of green chemistry to name:** avoid waste; atom economy; less toxic solvents (best: water, or none); renewable raw materials; *catalysts* instead of reagents; lower energy; degradable products; prevention of accidents.

## In the lab: from the flask to the pure substance

!flow reflux ; separating_funnel ; drying ; distillation | Making an ester. Each step removes something different.

| Step | What for? |
| **reflux** | heat for hours without losing vapour. *Never close the top!* |
| separating funnel + NaHCO₃ | takes out leftover acid; release the CO₂ |
| anhydrous MgSO₄ | binds water |
| **distillation** | separates by boiling point |
| recrystallisation (solids) | hot: dissolves; cold: pure crystals |

*How pure?* A sharp melting point = pure. Impurities make it **lower and wider**.

## Printout 1: mass spectrum

The peak at the highest m/z (apart from tiny isotope peaks): **M⁺ = molar mass**.

| Loss | Lost | m/z of the fragment | Is |
| 15 | CH₃ | 15 | CH₃⁺ |
| 17 | OH | 29 | C₂H₅⁺ or CHO⁺ |
| 29 | C₂H₅ or CHO | 31 | CH₂OH⁺: primary alcohol |
| 45 | COOH | 43 | CH₃CO⁺ or C₃H₇⁺ |

*Isotopes:* M and M+2 as 3 : 1 → chlorine. 1 : 1 → bromine.

## Printout 2: infrared

Bonds are springs. Each vibrates at its own frequency.

| Bond | cm⁻¹ | Looks like |
| O–H (alcohol) | 3200–3600 | broad, round |
| O–H (acid) | 2500–3300 | *very* broad, swallows C–H |
| N–H | 3300–3500 | one or two points |
| C–H | 2850–3100 | nearly always there |
| **C=O** | 1670–1750 | strong, sharp: look here first |
| C=C | 1610–1680 | medium |
| *fingerprint* | below 1500 | compare with a library |

::: Quick decisions
? A: 1715 only. B: 3350 broad, no peak at 1700. C: 1710 and 2500–3300. D: 1740, nothing above 3100. 
= A ketone (or aldehyde), B alcohol, C carboxylic acid, D ester
:::

## Printout 3: NMR

**¹³C:** number of peaks = number of *different* C environments.
**¹H:** four pieces of information.

| Look at | Tells you |
| number of signals | different H environments |
| **shift** δ | neighbourhood: 0.9 CH₃, 2.1 next to C=O, 3.5–4.1 next to O, 9–10 CHO, 11–12 COOH |
| area (integration) | how many H |
| **splitting** | n neighbouring H → **n + 1** lines |

!draw 360 196 ; - 20,150 344,150 K 3 ; - 60,150 60,96 B 4 ; - 68,150 68,50 B 4 ; - 76,150 76,50 B 4 ; - 84,150 84,96 B 4 ; - 200,150 200,24 R 4 ; - 292,150 292,86 G 4 ; - 300,150 300,30 G 4 ; - 308,150 308,86 G 4 ; t 72 34 "quartet, 2H" 13 B ; t 200 16 "singlet, 3H" 13 R ; t 296 20 "triplet, 3H" 13 G ; t 72 170 "4.1" 13 ; t 200 170 "2.0" 13 ; t 300 170 "1.3" 13 ; t 180 190 "δ in ppm" 13 | Ethyl ethanoate, CH₃COOCH₂CH₃. Quartet + triplet = an *ethyl group*: the best-known pattern of all.

::: The splitting explained
? Why is CH₂ a quartet and the CH₃ at 2.0 a singlet?
CH₂ has 3 neighbours: 3 + 1 = 4. The CH₃CO has a C without H beside it: 0 + 1.
= *Count the neighbours, not yourself.* H on O usually does not split
:::

## The case

::: Combine everything
? C 66.7%, H 11.1%, O 22.2%. M⁺ = 72; fragments 57, 43, 29. IR: 1715 strong, nothing above 3100. ¹H NMR: δ 1.1 triplet 3H; 2.1 singlet 3H; 2.4 quartet 2H.
Formula: 66.7 ÷ 12 : 11.1 ÷ 1 : 22.2 ÷ 16 = 5.56 : 11.1 : 1.39 = 4 : 8 : 1 → C₄H₈O (72 ✓)
IR: C=O, no OH → aldehyde or ketone. No signal at 9–10 → ketone.
Triplet + quartet: CH₃CH₂–. Singlet at 2.1: CH₃–CO.
Check: 72 − 15 = 57 ✓, 72 − 29 = 43 (CH₃CO⁺) ✓
= Butan-2-one
:::

**Strategy:** formula → degree of unsaturation → IR (groups) → NMR (skeleton) → MS as a check. *Every* piece of data must fit. One that doesn't fit is more important than five that do.

> Degree of unsaturation = (2C + 2 + N − H − halogens) ÷ 2. Each ring or double bond: 1. Benzene ring: 4.

## Chromatography, quantitative

**HPLC / GC:** retention time = *who*, area = *how much* (calibration curve).

::: Doping test
? Standards (µg/L → area): 10 → 240, 20 → 480, 40 → 960. The sample was diluted 5 times and gives 600. Concentration?
24 per µg/L; 600 ÷ 24 = 25; × 5
= 125 µg/L. (The dilution factor is forgotten in every second paper)
:::

*Real cases from Australia:* the National Measurement Institute checks whether "Australian honey" was stretched with syrup. Isotope ratios (¹³C/¹²C) reveal sugar cane and corn. In 2018 this caused a scandal in the supermarkets.

## From a rainforest seed to the vet

From the seeds of the **blushwood tree** (*Fontainea picrosperma*), found only on the Atherton Tableland, chemists in Brisbane isolated EBC-46, *tigilanol tiglate*. Its structure was solved with NMR and MS. It is injected into tumours and is approved for dogs; tests on humans are under way. The whole unit in one molecule: isolate, prove the structure, make it available, test.

## Common errors

- Atom economy calculated from the masses *used* instead of from the equation.
- "NMR shows how many H there are." It shows the *ratio*.
- m/z of the highest peak read as the M+1 peak.
- "Reflux separates." It only heats without loss.
- O–H of acid and alcohol mixed up: look at the width.

## Become an analyst

Go to the free database *SDBS* and look up butan-1-ol, butan-2-one, ethyl ethanoate and butanoic acid. Print the IR and NMR spectra without names, shuffle them, and let a partner assign them. Then make it harder: propan-1-ol against propan-2-ol. Which *single* signal decides the matter?
