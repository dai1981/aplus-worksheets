## Newton against Huygens

Newton said that light is made of particles: it casts sharp shadows. Huygens said that it’s a wave. For a hundred years Newton’s fame won. Then in 1801, Thomas Young let sunlight through two narrow openings, and where light met light, there was … **darkness**. Two particles can’t add up to nothing. Two waves can.

## Snell’s law, with numbers

**n₁ sin θ₁ = n₂ sin θ₂**, and λ shrinks too: λ₂ = λ₁ ÷ n

::: Into water
? Light with λ = 600 nm hits water (n = 1.33) at 50.0°. Find the angle, the wavelength and the colour under water.
sin θ₂ = sin 50.0° ÷ 1.33 = 0.766 ÷ 1.33, about 0.576
θ₂ is about 35.2°
600 ÷ 1.33 is about 451 nm
= 35.2°, 451 nm, and still orange. Colour depends on the **frequency**, and that doesn’t change.
:::

**Dispersion:** n is a little larger for violet than for red, so a prism spreads white light, and raindrops make rainbows.

::: Critical angle for a fibre
? The core has n = 1.48, the coat 1.46. What’s the critical angle?
sin θ_c = 1.46 ÷ 1.48, about 0.986
= About 80.6°. Light must run nearly along the fibre, and that’s fine.
:::

## Huygens’ idea

Every point on a wavefront sends out a tiny round wave. Add them up, and you get the next front. It explains refraction (one side slows first) and **diffraction**: behind an opening, the waves spread.

How much? It depends on **λ ÷ width**. Sound (λ about 1 m) bends round a door. Light (λ about 0.0005 mm) hardly does. That’s why you can *hear* your brother in the next room but not see him.

## Young’s two slits

!draw 360 180 ; > 14,90 70,90 #d99a00 ; r 80 14 8 58 K ; r 80 78 8 24 K ; r 80 108 8 58 K ; r 320 10 8 160 #dfe5e8+K ; - 88,75 320,48 S 2 ; - 88,105 320,48 S 2 ; ~ 88,90 320,90 S 2 ; r 314 84 6 12 #f2b632 ; r 314 42 6 12 #f2b632 ; r 314 126 6 12 #f2b632 ; t 342 94 "m=0" 11 K ; t 343 52 "m=1" 11 K ; t 343 136 "m=1" 11 K ; t 104 80 "d" 13 K ; t 200 106 "L" 14 K ; t 306 72 "Δx" 13 K ; t 34 78 "laser" 12 K | One path is longer. If it’s longer by a whole wavelength, crest meets crest: bright.

- **bright:** path difference = mλ
- **dark:** path difference = (m − ½)λ
- distance between bright lines: **Δx = Lλ ÷ d**

::: Measure light with a ruler
? Slits 0.20 mm apart, screen 3.0 m away. Ten gaps between bright lines measure 9.5 cm. What’s λ?
Δx = 9.5 ÷ 10 = 0.95 cm = 9.5 × 10⁻³ m
λ = Δx × d ÷ L = 9.5 × 10⁻³ × 2.0 × 10⁻⁴ ÷ 3.0
= About 6.3 × 10⁻⁷ m, or 630 nm: red. You’ve just measured something thinner than a hundredth of a hair with a school ruler.
:::

::: What happens to the pattern?
? Say *wider* or *narrower*: (a) blue instead of red, (b) slits closer together, (c) the whole thing under water.
Δx = Lλ ÷ d
(a) λ smaller (b) d smaller (c) λ smaller
= narrower, **wider**, narrower
:::

## One slit, and why telescopes are large

A single slit also makes stripes: a **wide, bright middle**, twice as wide as the others. *Dark* where w sin θ = mλ. (Bright for two slits, dark for one: same-looking formula, opposite meaning!)

::: Narrower gives wider
? Light of 500 nm passes a slit of 0.10 mm. The screen is 2.0 m away. How wide is the middle stripe? And with 0.05 mm?
to the first dark: 2.0 × 5.0 × 10⁻⁷ ÷ (1.0 × 10⁻⁴) = 0.010 m
both sides: 2.0 cm
= 2.0 cm, and 4.0 cm. The tighter you squeeze light, the more it spreads.
:::

Every lens is an opening, so every image is blurred by diffraction. A larger mirror blurs less. Canada built the guide camera and a spectrograph for the **James Webb Space Telescope**, whose mirror is 6.5 m wide because infrared, with its longer λ, needs it.

## Gratings

Thousands of slits: same places, but sharp, bright lines. **d sin θ = mλ**

::: A CD as a rainbow machine
? A CD’s tracks are 1.6 µm apart. At which angle is green light (530 nm) in the first order? How many orders are there?
sin θ = 530 ÷ 1600, about 0.331
the most: m ≤ 1600 ÷ 530, about 3.02
= About 19.3°; 3 orders on each side
:::

Astronomers split starlight this way and read which elements are in it. Helen Sawyer Hogg of the University of Toronto studied variable stars and wrote about the sky in the *Toronto Star* for 30 years.

## Thin films: colours without paint

A soap bubble or oil on a wet parking lot: light reflects from the front *and* the back of the film, and the two waves meet.

**A flip counts as half a wave.** Reflecting from a *slower* medium (higher n) flips the wave; from a faster one doesn’t.

| | Flips | Bright when |
| soap film in air | one | 2t = (m − ½)λ_film |
| coating on glass, n between | two | 2t = mλ_film |

::: Anti-glare glasses
? A coating with n = 1.38 on glass (1.52) shall cancel green light, 550 nm. How thin?
two flips → *dark* when 2t = ½λ_film
λ_film = 550 ÷ 1.38, about 399 nm
t = 399 ÷ 4
= About 100 nm. Red and blue still reflect a bit, so your lenses shine purple.
:::

::: Why does a bubble go black before it pops?
? The film at the top gets thinner and thinner.
Thickness nearly 0: no path difference.
But one of the two waves is flipped.
= They cancel for *every* colour: black. You’ve about a second left.
:::

## Polarization: the proof that it’s sideways

Only **transverse** waves can be polarized. Two filters at 90° block everything.

- Glare from a lake or a snowy road is mostly polarized flat, so sunglasses have upright filters.
- LCD screens: turn your phone with polarized glasses on.
- Bees see the polarization of the blue sky and find their way when the Sun is hidden.

::: Two filters
? Unpolarized light passes a filter and then a second one turned by 60°. How much is left? (Malus: I = I₀ cos² θ)
first: a half
second: cos² 60° = 0.25
0.5 × 0.25
= 12.5%
:::

## The whole spectrum

Maxwell found that changing electric and magnetic fields drive each other through empty space, at a speed he could calculate from two lab numbers. It came out as 3.0 × 10⁸ m/s. *So light is an electromagnetic wave.*

In 1901, Marconi received a radio signal from England on Signal Hill in Newfoundland. And **Reginald Fessenden**, born in East Bolton, Québec, and raised in Ontario, sent the first *voice* by radio in 1900. The first words were about the weather: “Is it snowing where you are, Mr. Thiessen?”

## For the course

Make one card with three columns, **two slits / grating / one slit**, and write for each: what the letter in front means (d or w), whether mλ gives *bright* or *dark*, and what happens if it gets smaller. For thin films, always count the flips first, before you touch a formula.
