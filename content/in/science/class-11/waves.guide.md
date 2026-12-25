## The stadium wave

At Eden Gardens a wave runs through the stands. Every spectator gets up and sits down, nobody moves to the next seat, and still something goes round the ground: a *shape*. This is a **wave**: it carries energy, not matter.

Two kinds: **transverse** (to and fro across the direction: string, stadium, light) and **longitudinal** (along it: sound, slinky). Inside a gas or a liquid only the second kind exists, because there is no shear stiffness.

## Reading the equation

> y(x, t) = a sin(kx − ωt + φ)

| Symbol | Means | Formula |
| a | amplitude | half the distance crest–trough |
| k | wave number | 2π/λ |
| ω | angular frequency | 2πf |
| v | speed | ω/k = fλ |

kx **−** ωt: runs in the direction of *+x*. With **+** it runs to −x.

::: Take it apart
? y = 0.02 sin(8x − 40t) in SI units. Find wavelength, frequency, speed, direction, and the greatest speed of a particle.
λ = 2 × 3.14 ÷ 8 = 0.785 m
f = 40 ÷ 6.28, about 6.37 Hz
v = 40 ÷ 8 = 5 m/s
particle: aω = 0.02 × 40 = 0.8
= 0.785 m; 6.4 Hz; 5 m/s to +x; 0.8 m/s. *Wave speed and particle speed are two things!* The first is constant, the second is not.
:::

## What sets the speed? The medium

> string: v = √(T/μ)
>
> gas: v = √(γp/ρ) = √(γRT/M)

Newton first took √(p/ρ) and got 280 m/s, 15% too little. **Laplace** saw why: compressions are so quick that the heat cannot get away, so *adiabatic*, factor γ. With 1.4 one gets 331 m/s. This correction is a popular 3-mark question.

::: What changes the speed of sound?
? Pressure is doubled at constant temperature. The temperature goes from 0 °C to 27 °C. The air becomes damp. What does v do?
Pressure: ρ doubles as well, nothing happens.
√(300 ÷ 273) is about 1.048, so 331 × 1.048 is about 347
Damp air is *lighter* (18 against 29): a little faster.
= Unchanged; about 347 m/s; slightly more.
:::

## Standing still by meeting

Two equal waves run against each other: **standing wave**, y = 2a sin kx cos ωt. *Nodes* stay still, *antinodes* swing most. From node to node is λ/2.

!draw 340 170 ; c B 3 "M30,40 Q165,-10 300,40" ; c B 3 "M30,40 Q165,90 300,40" ; c R 3 "M30,120 Q97,75 165,120 Q232,165 300,120" ; c R 3 "M30,120 Q97,165 165,120 Q232,75 300,120" ; r 22 20 8 130 S ; r 300 20 8 130 S ; t 165 44 "1st harmonic, L = λ/2" 12 K ; t 165 164 "2nd harmonic, L = λ" 12 K | A string fixed at both ends

| What | Frequencies | Harmonics |
| string | n × v/2L | all |
| open pipe (bansuri) | n × v/2L | all |
| closed pipe (one end) | (2n − 1) × v/4L | only *odd* |

A closed pipe sounds an octave lower than an open one of the same length, and different, because the even harmonics are missing.

::: The sitar player’s finger
? A string of 90 cm sounds at 200 Hz. Where must she press to get 300 Hz? By how much would she have to raise the tension instead?
f × L stays the same: 200 × 90 ÷ 300 = 60 cm
f ∝ √T: (300 ÷ 200)² = 2.25
= Let 60 cm swing, or 2.25 times the tension. The finger is quicker.
:::

::: How long is the tube?
? A tube closed at one end gives its first resonance with a 340 Hz fork at 24 cm and the second at 74 cm. Find the speed of sound.
74 − 24 = 50 cm = λ/2, so λ = 1 m
340 × 1 = 340
= 340 m/s. By taking the *difference* the end correction drops out. That is the trick of the resonance-tube experiment.
:::

## Beats: hearing the difference

Two nearly equal tones: loud, soft, loud, soft. Beat frequency = **|f₁ − f₂|**.

::: Tuning the tanpura
? With a fork of 256 Hz a string gives 4 beats a second. You tighten it a little, and there are only 2. What was its frequency?
256 + 4 = 260 or 256 − 4 = 252
Tightening raises f, and the beats got fewer.
= 252 Hz. If it had been 260, there would have been more beats.
:::

At a **fixed** end a wave is reflected upside down (phase π), at a free end the right way up.

The *Doppler effect* is no longer in the CBSE list for Class 11, but it is for some entrance exams: the horn of a passing truck drops in pitch.

## In the lab

Two experiments: *sonometer* (f against L, f against √T) and *resonance tube*. A paper rider on the wire jumps off at resonance. For the graph take f against **1/L**: a straight line, whereas f against L is a curve.

**Write it yourself:** fill four equal glass bottles with different heights of water and blow over them. Measure the frequency with a phone app and the length of the *air* column. Is f × L constant? If not quite: add a small correction to L (about 0.6 of the inner radius of the neck) and calculate again.
