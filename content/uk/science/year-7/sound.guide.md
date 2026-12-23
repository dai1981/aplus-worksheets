## A slinky is better than a rope

Many books draw sound as a wavy line. That line is a *graph*, not a picture. In the air nothing goes up and down.

Take a slinky with a friend. Push and pull it **along** its length. You see bunches running through. That is sound: **compressions** (particles close together) and **rarefactions** (further apart). The particles only swing to and fro on the spot. A wave whose wiggle goes in the direction of travel is called **longitudinal**.

!draw 440 110 ; - 20,20 20,70 K 2 ; - 26,20 26,70 K 2 ; - 32,20 32,70 K 2 ; - 39,20 39,70 K 2 ; - 56,20 56,70 K 2 ; - 78,20 78,70 K 2 ; - 100,20 100,70 K 2 ; - 116,20 116,70 K 2 ; - 123,20 123,70 K 2 ; - 129,20 129,70 K 2 ; - 135,20 135,70 K 2 ; - 142,20 142,70 K 2 ; - 159,20 159,70 K 2 ; - 181,20 181,70 K 2 ; - 203,20 203,70 K 2 ; - 219,20 219,70 K 2 ; - 226,20 226,70 K 2 ; - 232,20 232,70 K 2 ; - 238,20 238,70 K 2 ; - 245,20 245,70 K 2 ; > 280,45 340,45 G ; t 130 98 "close" 13 ; t 180 98 "apart" 13 ; t 384 50 "travels" 14 G | From one tight bunch to the next is one *wavelength*.

::: Does the air arrive?
? A drum is hit at one end of the hall. Does the air from the drum fly to your ear?
Think of the slinky: does the first ring get to your friend?
= No. Only the *pattern*, and the energy, travels
:::

## Reading an oscilloscope

A microphone turns the vibration into an electrical signal, and the screen draws it.

- **Height** of the wave = amplitude = **loudness**
- **Number** of waves on the screen = frequency = **pitch**

!fn 0 10 -4 4 1 1 2*sin(2*pi*x/5) | Two waves in 10 thousandths of a second.

!fn 0 10 -4 4 1 1 3.5*sin(2*pi*x/2.5) | And this one?

::: Compare
? What is different about the second sound?
Higher waves, and 4 instead of 2.
= It is louder *and* higher in pitch: one octave higher, because the frequency has doubled
:::

::: Work out the frequency
? In the first picture one wave takes 5 thousandths of a second. How many fit into one second?
1000 ÷ 5 = 200
= 200 Hz
:::

## Who hears what?

| | from | to |
| human (young) | 20 Hz | 20,000 Hz |
| human aged 60 | 20 Hz | 12,000 Hz |
| dog | 65 Hz | 45,000 Hz |
| bat | 2,000 Hz | 110,000 Hz |
| elephant | 16 Hz | 12,000 Hz |

::: The teenager alarm
? In 2005 a shopkeeper in Wales put up a box that buzzes at 17,000 Hz, to drive away teenagers. Why did his grown-up customers not complain?
= With age we lose the high notes first. (Is it fair? People still argue about that)
:::

## How fast?

| Material | Speed in m/s |
| vacuum | 0 |
| air | 340 |
| water | 1,500 |
| wood | about 4,000 |
| steel | 5,000 |

::: Why is steel so quick?
? Explain with particles.
= They are close together and firmly linked, so a knock is passed on at once
:::

::: Rail track
? A worker hits a steel rail 1,700 m away. When does the sound arrive through the steel, and when through the air?
1700 ÷ 5000 = 0.34
1700 ÷ 340 = 5
= After 0.34 s and after 5 s. (Never put your ear on a railway line!)
:::

::: Measure it yourself
? Stand 80 m from a big wall. Clap in time with the echo, so that each clap falls exactly on the echo of the last one. Your friend counts: 20 claps take 9.6 s.
To the wall and back: 160 m.
9.6 ÷ 20 = 0.48
160 ÷ 0.48 is about 333
= About 333 m/s. Not bad for two hands and a phone
:::

## Echoes at work

Ultrasound (above 20,000 Hz) from a ship goes to the bottom and back.

::: How deep?
? The echo comes back after 0.4 s.
1500 × 0.4 = 600
600 ÷ 2 = 300
= 300 m. Do not forget to halve it: that is the most common mistake in the test
:::

Bats do it in the dark. Doctors do it with unborn babies, because it is harmless. A bath of ultrasound cleans jewellery and dentists’ tools.

**Soft** materials absorb sound: curtains, carpets, foam. **Hard** ones reflect it. That is why an empty room rings. The Whispering Gallery in St Paul’s in London is the opposite: a whisper creeps along the curved wall, and can be heard 34 m away.

## From drum to brain

!flow ear_drum ; three_bones ; cochlea ; nerve | Sound becomes movement, movement becomes a signal.

In the **cochlea**, a snail filled with liquid, there are about 15,000 tiny hair cells. Loud noise breaks them, and they **never grow back**.

| | Decibels | Safe for |
| normal talk | 60 dB | as long as you like |
| busy road | 80 dB | 40 hours a week |
| earphones at full | 100 dB | only 15 minutes a day |
| concert, near the front | 105 dB | 5 minutes |

::: Turn it down
? Every 3 dB less doubles the safe time. 100 dB is safe for 15 minutes. How long is 94 dB?
Two steps of 3 dB: 15 × 2 × 2 = 60
= One hour
:::

**Evelyn Glennie** from Aberdeenshire has been deaf since the age of 12. She is one of the best drummers in the world. She often plays barefoot, and feels the sound: low notes in her legs, high ones in her face and neck. In 2012 she led a thousand drummers at the opening of the London Olympics. Sound is vibration, and there is more than one way to notice it.

::: Loudspeaker and microphone
? Both contain a thin cone, a coil and a magnet. What does each turn into what?
= Speaker: electrical signal → movement → sound. Microphone: the same backwards. You can even speak into an old earphone and record it
:::
