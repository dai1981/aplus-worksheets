## An "act of despair"

Berlin, 1900. Max Planck has a formula that fits the glow of hot ovens perfectly, but he can only derive it if he assumes something absurd: energy is given off in *portions*. He later called it an act of despair and hoped the assumption would disappear again. It didn't. Your phone, the laser at the checkout and the solar panel on the roof all exist because of those portions.

## Clue 1: hot bodies

> **λmax = 2.898 × 10⁻³ ÷ T** (Wien); power per area **P/A = σT⁴**, σ = 5.67 × 10⁻⁸

::: A fire and a person
? Embers of a campfire (1100 K) and human skin (306 K): λmax? Which one can a thermal camera of a rescue drone see?
2.63 µm; 9.47 µm
= Both lie in the infrared. The embers look red since the *edge* of their spectrum reaches into the visible. Drones find missing bushwalkers at night at 8–14 µm
:::

Classical physics predicted infinite radiation in the UV. With E = hf high frequencies are *expensive*, and at a given temperature hardly any oscillator can pay for them.

## Clue 2: light knocks electrons out

> **hf = φ + Ek(max)**, **eV₀ = Ek(max)**, f₀ = φ/h

| Observation | Wave says | Photon says |
| below f₀ nothing, however bright | impossible | one photon has too little |
| electrons come off *at once* | must first collect energy | one hit is enough |
| brighter → more electrons, not faster ones | faster | more photons, each the same |
| higher f → faster | no reason | each photon brings more |

!draw 360 206 ; - 60,120 344,120 K 3 ; - 60,196 60,14 K 3 ; - 140,120 316,26 B 4 ; ~ 140,120 60,163 B 3 ; o 140 120 5 R ; o 60 163 5 R ; t 142 142 "f₀" 15 R ; t 34 168 "−φ" 15 R ; t 226 48 "gradient = h" 14 B ; t 322 142 "f" 15 ; t 104 24 "Ek(max)" 14 ; t 256 182 "other metal: parallel line" 13 D | The gradient is the same for *all* metals: Planck's constant. This graph is the favourite question of every exam.

::: All in one
? Light of 250 nm falls on zinc (φ = 4.3 eV). Ek? Speed? V₀? What if the light is made three times as bright? (hc = 1240 eV nm)
1240 ÷ 250 = 4.96 eV → Ek = 0.66 eV = 1.06 × 10⁻¹⁹ J
v = √(2 × 1.06 × 10⁻¹⁹ ÷ 9.11 × 10⁻³¹) = 4.8 × 10⁵ m/s
= V₀ = 0.66 V. Three times as many electrons, three times the current, *V₀ unchanged*
:::

::: How many photons?
? A 1.0 mW laser pointer at 650 nm: photons per second?
E = 6.63 × 10⁻³⁴ × 3.00 × 10⁸ ÷ 650 × 10⁻⁹ = 3.06 × 10⁻¹⁹ J
1.0 × 10⁻³ ÷ 3.06 × 10⁻¹⁹
= 3.3 × 10¹⁵. That's why we do not notice the grains
:::

**Solar cells** use a related effect *inside* silicon (gap 1.1 eV): photons above it lift an electron, the surplus becomes heat, photons below pass through. This limits a single layer to about 33%. The *PERC* cell from *Martin Green's* group at UNSW in Sydney, in which light gets a second chance at a mirror on the back, was for years built into most of the world's new panels.

## Clue 3: lines instead of a rainbow

> Hydrogen: **Eₙ = −13.6 eV ÷ n²**; ΔE = hf

!draw 360 206 ; - 70,186 300,186 K 3 ; - 70,96 300,96 K 3 ; - 70,64 300,64 K 3 ; - 70,46 300,46 K 3 ; ~ 70,24 300,24 S 2 ; t 34 190 "n = 1" 13 ; t 34 100 "n = 2" 13 ; t 34 68 "n = 3" 13 ; t 34 50 "n = 4" 13 ; t 330 190 "−13.6" 13 ; t 330 100 "−3.4" 13 ; t 330 68 "−1.51" 13 ; t 330 50 "−0.85" 13 ; t 330 28 "0 eV" 13 ; > 110,96 110,182 V ; > 134,64 134,182 V ; > 158,46 158,182 V ; > 206,64 206,92 R ; > 232,46 232,92 B ; t 134 14 "to n = 1: UV" 13 V ; t 246 126 "to n = 2: visible" 13 | Not to scale. Lines lie closer and closer together towards 0 eV.

::: Can it be absorbed?
? Hydrogen in the ground state is hit by a) a 10.2 eV photon, b) an 11.0 eV photon, c) an *electron* with 11.0 eV, d) a 15.0 eV photon.
a) exactly 1 → 2: yes. b) no level fits: passes through. c) yes: gives off 10.2 and flies on with 0.8. d) ionised, 1.4 eV left over.
= Photons all or nothing, electrons can give change
:::

**Dark lines** in the sunlight: cooler gas in front takes out *its* colours and sends them on in all directions. The strontium spectrum also sits in atomic clocks, and *Alan Walsh* at CSIRO in Melbourne turned the effect into atomic absorption spectroscopy in the 1950s: today it stands in every water, food and mining laboratory.

## Clue 4: matter waves

> **λ = h/(mv)**; for accelerated electrons λ = h ÷ √(2meV)

::: Who diffracts?
? a) a 160 g cricket ball at 40 m/s, b) an electron accelerated by 100 V. λ? Compare with the distance between atoms (about 0.2 nm).
a) 6.63 × 10⁻³⁴ ÷ 6.4 = 1.0 × 10⁻³⁴ m
b) √(2 × 9.11 × 10⁻³¹ × 1.60 × 10⁻¹⁷) = 5.40 × 10⁻²⁴; h ÷ this
= a) hopelessly small b) 0.12 nm: crystals act as a grating. Here lies the principle of the *electron microscope*
:::

It also explains Bohr's orbits: only whole numbers of wavelengths fit on the circle, 2πr = nλ. Just as with a guitar string only certain tones are possible.

**Double slit with single electrons:** each arrives as a *dot*. After thousands of them the dots form *stripes*. As soon as you measure through which slit each one goes, the stripes vanish. Nobody has found a picture in everyday life for this. The equations work to ten decimal places.

## Quantum in Sydney

In 2012 *Michelle Simmons'* team at UNSW built a transistor from a **single phosphorus atom**, placed exactly in silicon. Such atoms are to serve as *qubits*: not 0 or 1, but both at once until it's measured. Whether the big quantum computer will come, and when, is open. The atom in its place is real.

## Mistakes with tradition

- eV and J mixed in the same equation.
- "The intensity raises the kinetic energy."
- ΔE = E₂ − E₁ with only one minus sign.
- "Photons have mass, since E = mc²."
- λ in nm put into c = fλ without 10⁻⁹.
- "The electron *is* sometimes a particle, sometimes a wave." It is neither. Both are models.

## Measure h at home

Three LEDs (red, green, blue), a 9 V battery, a potentiometer, a voltmeter. In a dark room turn up the voltage until each one just begins to glow. Plot eV against f = c/λ (λ from the packet). The gradient is h. Values between 5 and 8 × 10⁻³⁴ are a success. What *systematic* error does "just begins to glow" contain?
