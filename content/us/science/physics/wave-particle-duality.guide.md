## A question that has no simple answer

*What is light?* For Newton it was a stream of particles. In 1801 Thomas Young showed that it is a wave, and everybody was satisfied for a hundred years. Then in 1905 a young clerk in a patent office in Bern wrote a paper that said: in some experiments light behaves like a hail of little portions. His name was Albert Einstein, and he received the Nobel Prize for exactly this. Who is right? Both. This page shows the evidence, and when to use which picture.

## Evidence for waves

**The double slit.** Light goes through two narrow slits. If it were a stream of bullets, you would see two bright stripes. You see many.

!draw 360 200 ; r 20 88 34 14 R+K 3 ; > 56,95 104,95 R "" 4 ; - 118,16 118,78 K 6 ; - 118,86 118,104 K 6 ; - 118,112 118,176 K 6 ; ~ 120,82 290,26 R 2 ; ~ 120,82 290,95 R 2 ; ~ 120,82 290,164 R 2 ; ~ 120,108 290,26 R 2 ; ~ 120,108 290,95 R 2 ; ~ 120,108 290,164 R 2 ; r 294 10 26 170 #3a3f44- ; r 294 86 26 18 R- ; r 294 52 26 14 #c94a45- ; r 294 124 26 14 #c94a45- ; r 294 20 26 12 #8f3532- ; r 294 158 26 12 #8f3532- ; t 118 194 "two slits" 13 ; t 306 194 "screen" 13 ; t 200 190 "bright and dark" 12 | Crest on crest: bright. Crest on trough: dark.

**Light plus light can be darkness.** This is only possible with waves. Diffraction (bending around edges) and polarization (sunglasses that block glare) are also wave effects.

::: Explain
? The path from the lower slit to a dark stripe is half a wavelength longer than from the upper one. Why is it dark there?
= A crest from one slit always meets a trough from the other, and they cancel
:::

## Evidence for particles

**The photoelectric effect.** Light hits a metal, and electrons fly out. Compare what a wave model predicts with what really happens.

| | Waves predict | Observed |
| weak light | the electrons have to wait until enough energy has been collected | they come *at once* |
| strong red light on zinc | much energy, so electrons | **none**, no matter how bright |
| weak UV light on zinc | hardly any effect | electrons |
| brighter light | faster electrons | *more* electrons, but not faster ones |

Four times the wave model fails. Einstein's idea: light comes in portions, **photons**, each with the energy

E = h × f  (h = 6.63 × 10⁻³⁴ J·s)

One photon meets one electron. Either it is enough, or it is not.

!draw 360 210 ; r 14 150 150 40 #9aa3a8+K 4 ; r 196 150 150 40 #9aa3a8+K 4 ; t 89 176 "zinc" 15 W ; t 271 176 "zinc" 15 W ; c R 3 "M30 40Q38 26 46 40T62 40T78 40" ; > 76,44 94,140 R "" 3 ; c R 3 "M72 22Q80 8 88 22T104 22T120 22" ; > 116,28 130,140 R "" 3 ; c P 3 "M214 40Q218 26 222 40T230 40T238 40T246 40" ; > 246,44 262,140 P "" 3 ; o 296 104 9 #9ccbe8+B ; t 296 109 "−" 14 ; > 304,96 330,62 B "" 4 ; > 266,146 290,114 S "" 2 ; t 60 74 "red" 14 R ; t 218 74 "UV" 14 P ; t 89 206 "many, but each too weak" 12 ; t 271 206 "a single one is enough" 12 | Not the total counts, but the energy of each portion.

Compare it with a vending machine that takes only dollar coins: a thousand pennies do not help.

::: Is it enough?
? Zinc needs 4.3 eV. Red photons have 1.8 eV, violet 3.1 eV, UV 5.0 eV. What happens in each case?
5.0 − 4.3 = 0.7
= Red and violet: nothing. UV: electrons with up to 0.7 eV.
:::

::: Calculate a photon
? Green light, f = 5.7 × 10¹⁴ Hz. Energy in J and in eV (1 eV = 1.6 × 10⁻¹⁹ J)?
6.63 × 10⁻³⁴ × 5.7 × 10¹⁴ ≈ 3.78 × 10⁻¹⁹ J. ÷ (1.6 × 10⁻¹⁹) ≈ 2.4
= 3.8 × 10⁻¹⁹ J = 2.4 eV
:::

Shortcut: E (eV) ≈ 1,240 ÷ λ (nm).

::: Many photons
? A 1 mW laser pointer at 650 nm: how many photons per second?
1,240 ÷ 650 ≈ 1.91 eV ≈ 3.05 × 10⁻¹⁹ J. 0.001 ÷ (3.05 × 10⁻¹⁹) ≈ 3.3 × 10¹⁵
= 3 quadrillion. That is why light seems continuous to us.
:::

## The strangest experiment

Make the light so weak that only **one photon at a time** is on its way. On the film, single dots appear at random places. A particle! But after a hundred thousand dots, the stripes of the wave pattern appear. Each photon lands like a particle, and the wave tells where it is *likely* to land.

And it gets stranger still: electrons, atoms, even large molecules do the same. Electron microscopes use the short wavelength of fast electrons to show details that light cannot show.

## Which model when?

| Situation | More useful |
| colors on a soap bubble or a CD | wave |
| a radio antenna, sound-like echoes | wave |
| solar cell, camera chip | particle |
| UV damages DNA, red light does not | particle |
| lenses and mirrors | rays (simplified waves) |
| X-ray pattern of a crystal | wave |
| X-ray knocks out an electron | particle |

Rule of thumb: when light **travels**, think of waves. When it is **absorbed or emitted**, think of photons. Low frequency: rather wave. High frequency: rather particle.

::: Choose
? (a) Anti-reflection coating on glasses. (b) A glow-in-the-dark star glows after blue light but not after red light. (c) A phone screen looks black through turned polarized glasses.
= (a) wave, (b) particle: a red photon has too little energy, (c) wave
:::

## Evaluate the argument

Every scientific argument has three parts. Example:

- **Claim:** Light consists of photons.
- **Evidence:** Even very bright red light frees no electrons from zinc.
- **Reasoning:** If the energy were spread evenly as in a wave, enough brightness would be sufficient. It is not. So it must be delivered in portions whose size depends on the frequency.

::: Judge this one
? "The double slit gives stripes. So light is a wave and *not* a particle."
= The evidence supports the wave model. But the last part goes too far: it ignores the photoelectric effect. Better: "In this experiment light behaves like a wave."
:::

::: Two models: bad science?
? A friend says, "If scientists need two models, they have not understood it." Reply.
= Models are tools with a range where they work. A street map and a subway map of the same city also show different things. Quantum theory combines both in one mathematical description. Only our everyday pictures "wave" and "ball" do not fit completely.
:::

## Mistakes

- "Brighter light has stronger photons." It has *more* photons.
- "Red has more energy because it is hot." Per photon red has the least of all visible colors.
- "Light turns from a wave into a particle." It does not change. What changes is what we ask it.
