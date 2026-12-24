## A message without a messenger

In May 1960 an earthquake shook Chile. Fifteen hours later the sea rose in Sydney Harbour and tore boats from their moorings. Not one drop of Chilean water had arrived. What had crossed the Pacific was *energy*. That's all a wave is: a disturbance that travels, while the medium stays where it is.

## The vocabulary, on one picture

!draw 360 180 ; ~ 24,90 344,90 D 2 ; c B 4 "M24 90C44 30 64 30 84 90S124 150 144 90S184 30 204 90S244 150 264 90S304 30 324 90" ; > 54,90 54,48 R ; t 92 38 "amplitude" 13 R ; - 54,22 174,22 G 3 ; - 54,16 54,28 G 3 ; - 174,16 174,28 G 3 ; t 114 14 "wavelength λ" 13 G ; t 114 166 "trough" 13 ; t 304 34 "crest" 13 | *Snapshot* of a transverse wave: distance runs along the bottom.

**First look at the axis!** If it says *distance*, you read off λ. If it says *time*, you read off the period T. Two pictures that look the same, two different quantities.

| | Transverse | Longitudinal |
| Particles vibrate | across the direction of travel | along it |
| You see | crests, troughs | compressions, rarefactions |
| Examples | string, light, S-waves | **sound**, P-waves |

> **v = fλ**, f = 1/T. The *source* fixes f. The *medium* fixes v. λ has to adjust.

::: From air into water
? A humpback whale off Hervey Bay sings at 400 Hz. λ in water (1500 m/s)? A microphone on the boat records the sound above water (343 m/s). What is f and λ there?
1500 ÷ 400 = 3.75 m
f stays at 400 Hz; 343 ÷ 400
= 0.858 m in air. *The frequency never changes at a boundary*
:::

::: The tsunami from Chile
? In the deep ocean v = √(gd). Average depth 4300 m. How long for 11 300 km? What happens near the shore, at 10 m?
√(9.8 × 4300) = about 205 m/s
1.13 × 10⁷ ÷ 205 = 55 100 s, about 15.3 h ✓
10 m: about 9.9 m/s
= At the coast the front is slowed down while the back still catches up: the wave becomes short and *high*
:::

## Reflection and refraction

> **n = c ÷ v** and **n₁ sin θ₁ = n₂ sin θ₂**, angles measured to the **normal**.

*Mnemonic:* slower → towards the normal. (If you push a trolley at an angle from the road onto sand, the first wheel is slowed down and it turns.)

::: Spearing barramundi
? Light from a fish hits the surface of the water (n = 1.33) at 30° to the normal. At which angle does it leave? Where does the hunter see the fish?
sin θ = 1.33 × sin 30° = 0.665
θ = about 41.7°
= The eye extends the ray in a straight line: the fish seems to lie *higher* than it is. Experienced hunters aim **below** the image. They learned this rule as children, thousands of years before Snell
:::

::: Total internal reflection
? Critical angle glass fibre (1.50) → cladding (1.46)? Which two conditions must be met?
sin θc = 1.46 ÷ 1.50
θc = about 76.7°
= From the *slower to the faster* medium, and *above* the critical angle. In this way 99% of Australia's internet traffic with the world runs through fibres on the sea bed
:::

## Superposition

When two waves meet, their displacements add. After that each one goes on as if nothing had happened.

| Path difference | Result |
| 0, λ, 2λ ... nλ | constructive: loud, bright |
| ½λ, 1½λ ... (n + ½)λ | destructive: quiet, dark |

::: Two loudspeakers
? They play 680 Hz in phase (v = 340 m/s). You stand 3.00 m from one and 3.75 m from the other. Loud or quiet?
λ = 0.500 m; difference 0.75 m = 1.5λ
= Quiet. Noise-cancelling headphones produce this "anti-sound" on purpose
:::

**Diffraction** is strong if the gap is about as large as λ. Therefore you hear someone around the corner (λ about 1 m), but you don't see them (λ about 5 × 10⁻⁷ m).

## Standing waves: how instruments work

A string fixed at both ends: only waves with *nodes at the ends* fit in.

> string, open pipe: **fₙ = nv ÷ 2L** (n = 1, 2, 3...). Pipe closed at one end: **fₙ = nv ÷ 4L** (n = **1, 3, 5**...)

::: The yidaki
? A yidaki (didjeridu) from north-east Arnhem Land is 1.40 m long. The lips close one end. Fundamental and next overtone, for a straight pipe? (v = 350 m/s in the warm, moist breath)
350 ÷ (4 × 1.40) = 62.5 Hz
× 3 = 187.5 Hz
= In reality the pipe widens towards the end, and this shifts the overtone. The maker chooses a trunk that termites have hollowed out, and taps on it to judge its tone. The players change their *mouth cavity* and so amplify certain overtones: acousticians at UNSW have measured it
:::

**Resonance:** if you drive a system at its natural frequency, the amplitude builds up. Useful in the microwave, the MRI, a swing. Dangerous in bridges. Remedy: *damping*, or shifting the natural frequency.

## Sound level

> 10 dB more = **10 times** the intensity, perceived as about twice as loud. Intensity ∝ 1/r².

::: At the concert
? At 2 m from the speaker there are 106 dB. At 20 m? How much does an earplug with 20 dB bring?
10 times the distance → 1/100 → −20 dB: 86 dB
= 20 dB less means 1/100 of the energy. From 85 dB a full working day damages hearing. At 100 dB it takes 15 minutes
:::

## Rule out these errors

- "The wave carries water to the beach." In open water a floating bottle goes round in a circle.
- "In water sound is slower, as in light." Sound: faster in water. Light: slower.
- "Louder sound travels faster." v depends only on the medium (and its temperature).
- Angle measured to the surface instead of to the normal.

## Experiment

Hold a tube in a bucket of water and a sounding tuning fork above it. Raise the tube until the note becomes loud: L₁. Go further to the second place: L₂. Then L₂ − L₁ = λ/2, whatever the shape of the end. Find v at two temperatures and check v ≈ 331 + 0.6T.
