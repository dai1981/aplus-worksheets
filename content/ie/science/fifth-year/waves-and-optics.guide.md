## The colours on a CD

Tilt an old CD in the light: a rainbow. It has 625 tracks on each millimetre. Shine a laser pointer on it (never into an eye!) and you get not one spot on the wall but several. They are the proof that light is a wave, and with a ruler you can measure how long the wave is.

## Where does nλ = d sin θ come from?

You need to be able to show this.

!draw 360 200 ; - 60,20 60,58 K 5 ; - 60,74 60,126 K 5 ; - 60,142 60,184 K 5 ; > 60,66 300,16 B "" 2 ; > 60,134 300,84 B "" 2 ; ~ 60,134 300,134 S 2 ; - 60,66 74,131 R 2 ; - 60,134 74,131 R 5 ; > 34,134 34,66 K "" 2 <> ; t 18 104 "d" 16 ; t 108 158 "d sin θ" 14 R ; > 108,146 72,136 R "" 1.5 ; t 150 126 "θ" 15 ; t 310 60 "to the screen" 12 | Two neighbouring slits, far from the screen

1. The screen is far away, so the two rays are nearly parallel.
2. The lower one has a longer way, by the red piece.
3. In the small right-angled triangle the hypotenuse is *d* and the angle at the top is θ. So the red piece is **d sin θ**.
4. For a bright spot the waves must arrive in step: the extra way must be a whole number of wavelengths.

**nλ = d sin θ** ∎

::: The laser in the lab
? A grating with 300 lines per mm. The second-order spots are 162 cm apart on a screen 200 cm away. What is λ?
d = 1 ÷ 300,000 m, about 3.33 × 10⁻⁶ m
tan θ = 81 ÷ 200 = 0.405, θ is about 22.05°, sin θ is about 0.3754
λ = 3.33 × 10⁻⁶ × 0.3754 ÷ 2
= About 6.26 × 10⁻⁷ m: 626 nm, red
:::

Measure from the left spot to the right one and halve it: then you need not know where the middle is.

::: How many orders?
? 600 lines per mm, 550 nm. What is the greatest n?
sin θ cannot be more than 1.
d ÷ λ = 1.667 × 10⁻⁶ ÷ 5.50 × 10⁻⁷, about 3.03
= 3, so 7 bright spots with the middle one
:::

## Snell, and the critical angle

**n = sin i ÷ sin r = c₁ ÷ c₂ = real depth ÷ apparent depth**

**Proof of n = 1 ÷ sin C.** Light goes from glass to air. At the critical angle C it just grazes the surface: the angle in air is 90°. Run it backwards: i = 90°, r = C. So n = sin 90° ÷ sin C = **1 ÷ sin C**. ∎

::: A fibre
? n = 1.50. What is the critical angle in air?
sin C = 1 ÷ 1.50 = 0.667
= About 41.8°
:::

Without a coat the glass would leak wherever it touches something. So real fibres have a **cladding** with a slightly smaller n. Transatlantic cables come ashore at Killala in Mayo and in Cork. A click travels to New York in under 30 ms.

**The plot.** Experiment: many pairs of i and r. Plot sin i against sin r. Slope = n. *Do not average n values*; the line shows outliers.

## Lenses and mirrors

**1/f = 1/u + 1/v** and **m = v ÷ u** (real +, virtual −)

::: Real and virtual
? A lens of f = 15 cm. An object at 20 cm, and then at 10 cm.
1/v = {1/15} − {1/20} = {1/60}: v = 60 cm, m = 3, real
1/v = {1/15} − {1/10} = −{1/30}: v = −30 cm, m = 3, virtual
= The first on a screen; the second is a magnifying glass.
:::

**Power** in dioptres: P = 1/f (in metres). Lens + lens: powers add.

## Stationary waves

Two equal waves in opposite directions. **Nodes** stay still, **antinodes** swing. Distance from node to node: **λ/2**.

- **String**, both ends fixed: λ = 2l ÷ n. All harmonics. **f = (1/2l) √(T/μ)**
- **Pipe closed at one end** (fundamental): λ = 4l. Only odd harmonics.
- **Open pipe:** λ = 2l, all.

::: Tune the fiddle
? The A string: 33 cm, 440 Hz. Where do you put the finger for B (494 Hz)?
f ∝ 1/l: l = 33 × 440 ÷ 494, about 29.4 cm
33 − 29.4
= About 3.6 cm from the end
:::

::: Speed of sound with a tube
? A 512 Hz fork over a tube in water: first resonance at 15.9 cm, tube diameter 2.5 cm.
End correction: 0.3d = 0.75 cm
λ = 4 × (0.159 + 0.0075) = 0.666 m
v = 512 × 0.666
= About 341 m/s
:::

## Doppler

**f′ = f c ÷ (c ± u)**: minus when it comes, plus when it goes.

::: The ambulance
? 750 Hz, 90 km/h (25 m/s), c = 340 m/s.
Coming: 750 × 340 ÷ 315, about 810
Going: 750 × 340 ÷ 365, about 699
= 810 and 699 Hz
:::

The same shift in starlight tells us that the galaxies are flying apart. And Garda speed guns use it.

## Polarisation

Only **transverse** waves can be polarised. Two filters crossed at 90°: dark. That works with light, not with sound. So light is transverse. Fishermen wear polaroids to take the glare off the Moy and see the salmon.

## Test yourself

1. In Young’s slits you push the slits together. What do the fringes do?
2. Blue or red: which is bent more by a prism? And by a grating?
3. A pipe closed at one end gives 85 Hz. What is the next harmonic?

*Answers: 1. they spread out. 2. prism: blue; grating: red. 3. 255 Hz.*
