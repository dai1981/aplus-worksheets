## Seeing a baby with sound

Three months before you were born, somebody probably already had a picture of you. No light was needed for it, and no X-rays. A small device sent sound of 5 million hertz into your mother's belly, listened to the echo, and a computer calculated a picture. Almost every technology that sends information without a wire uses one of only four tricks with waves. If you know them, you can explain them all.

## Trick 1: echo

Send, wait, listen. **distance = speed × time ÷ 2**

(÷ 2, because the wave goes there *and* back.)

| Device | Wave | Speed (m/s) | Finds |
| sonar | sound in water | 1,480 | sea floor, fish |
| ultrasound | sound in the body | 1,540 | baby, heart |
| radar | radio waves | 3.0 × 10⁸ | planes, rain |
| lidar | laser light | 3.0 × 10⁸ | cars, trees, ruins under the forest |

::: The sea floor
? The echo comes back after 5.2 s. How deep is the sea?
1,480 × 5.2 ÷ 2
= 3,848 m
:::

::: Inside the body
? Echoes from the front and the back of the baby's head arrive 0.000120 s apart. How wide is it?
1,540 × 0.000120 ÷ 2 = 0.0924
= 9.2 cm, normal at the end of pregnancy
:::

::: How fine must the clock be?
? A car's lidar must see differences of 3 cm. How exactly must it measure the time?
2 × 0.03 ÷ (3.0 × 10⁸) = 2 × 10⁻¹⁰
= 0.2 billionths of a second
:::

**Why such a high frequency?** Details smaller than the wavelength cannot be seen. At 5 MHz λ = 1,540 ÷ 5,000,000 ≈ 0.3 mm. Higher would be sharper, but it does not reach as deep, because tissue absorbs it more strongly. A typical *trade-off*.

## Trick 2: trap the light

In a glass fiber light runs along a thread that is as thin as a hair. When it hits the wall at a flat angle, it is reflected **completely**. This is called *total internal reflection*. It happens only from the slower into the faster medium, and only at flat angles.

!draw 360 150 ; r 14 40 332 50 #d8eef5+B 4 ; c R 4 "M14 66L70 42L130 88L190 42L250 88L310 42L346 70" ; t 180 24 "outside: light would be faster here" 13 ; t 180 114 "glass core" 14 ; t 180 138 "thousands of reflections per meter, almost no loss" 13 | Light in a glass fiber.

::: Across the ocean
? A signal goes 6,000 km through glass at 2.0 × 10⁸ m/s. How long does it take?
6 × 10⁶ ÷ (2.0 × 10⁸)
= 0.03 s
:::

A single fiber can carry millions of calls at once, because light of many colors runs through it at the same time, each with its own message.

## Trick 3: add and cancel

When two waves meet, their heights are added.

| Meeting | Amplitudes 5 and 3 | |
| crest on crest | 5 + 3 = 8 | stronger |
| crest on trough | 5 − 3 = 2 | weaker |
| crest on trough, both 5 | 0 | silence |

**Noise-canceling headphones:** a microphone hears the noise, a chip computes the mirror image, the loudspeaker plays it. Noise + anti-noise ≈ silence.

!draw 360 200 ; c R 3.5 "M14 40Q29 8 44 40T74 40T104 40T134 40" ; c B 3.5 "M14 104Q29 136 44 104T74 104T104 104T134 104" ; t 74 74 "+" 22 ; > 156,72 204,72 K "" 4 ; - 224,72 346,72 G 4 ; t 90 164 "noise and its mirror image" 13 ; t 284 104 "silence" 15 G | Destructive interference.

::: Why do low tones work better?
? An airplane engine at 100 Hz is easy to cancel, a baby's cry at 3,000 Hz hardly. Calculate both periods and explain.
1 ÷ 100 = 0.010 s. 1 ÷ 3,000 ≈ 0.00033 s
= The chip has to answer within a small part of a period. For the high tone there is hardly any time, and a small error makes it louder instead of quieter.
:::

## Trick 4: load information on a wave

A radio wave alone says nothing. You change it in time with the message: its height (AM), its frequency (FM), or in jumps for 0 and 1 (Wi-Fi, 5G). The receiver does the opposite.

**Which frequency for what?**

| | Low (700 MHz) | High (28 GHz) |
| range | many km, through walls | some 100 m, stopped by a leaf |
| data per second | little | very much |
| used for | country roads | stadium |

::: Mars
? Mars is between 55 and 400 million km away. How long does a command take? Why can nobody steer the rover with a joystick?
5.5 × 10¹⁰ ÷ (3.0 × 10⁸) ≈ 183 s. 4.0 × 10¹¹ ÷ (3.0 × 10⁸) ≈ 1,333 s
= 3 to 22 minutes, one way. The picture and the reply would be much too late. The rover has to decide by itself.
:::

## Waves carry energy, too

- **Solar cell:** a photon lifts an electron in silicon, and a current flows. Photons below 1.1 eV pass through unused; of stronger ones only a part is used. That is why a simple cell reaches at most about 33%.
- **Microwave oven:** 2.45 GHz, λ = 12 cm. Standing waves have hot and cold spots, about 6 cm apart. So the plate turns.

::: Measure the speed of light with chocolate
? Without the turntable, melted spots appear 6.1 cm apart. The label says 2,450 MHz. Calculate c.
The distance is half a wavelength: λ = 0.122 m. 0.122 × 2.45 × 10⁹
= 2.99 × 10⁸ m/s. Amazingly good!
:::

## GPS: put it all together

Each of at least 24 satellites sends its position and the exact time. Your phone receives them and calculates the distance from the delay. With one satellite you know that you are on a sphere, with two on a circle, with three at one of two points. A fourth one corrects the clock of your phone.

::: How exact?
? If the clock is wrong by 1 microsecond, how large is the error?
3.0 × 10⁸ × 10⁻⁶
= 300 m. That is why atomic clocks are on board, and even Einstein's relativity has to be taken into account (38 microseconds per day).
:::

## Communicate technical information

The standard wants you to explain a device to others. Plan it in five boxes:

| Box | Example: ultrasound |
| 1. Purpose | to see a baby without danger |
| 2. Wave | sound, 5 MHz, 0.3 mm in tissue |
| 3. Principle | part of the wave is reflected at each border between tissues |
| 4. From wave to information | time → depth, strength → brightness, many lines → picture |
| 5. Limits | bones and air reflect everything; the picture is grainy |

::: Find the gap
? "Fiber optics send the internet very fast with light through glass. It is much better than copper." What is missing for a technical text?
= The principle (total internal reflection), how 0 and 1 are shown (light on / off), numbers with units, and limits (it breaks when bent too sharply, and connections are expensive)
:::

Use at least two forms: a labeled drawing **and** a calculation or a table. And test it: can a classmate explain the device after reading your page, without asking you?
