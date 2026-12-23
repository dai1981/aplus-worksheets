## A photo from Pluto

In 2015 the probe *New Horizons* flew past Pluto. It sent its pictures over a distance of 4.8 billion km, with a transmitter as weak as two refrigerator lamps. What arrived on Earth was a tiny whisper in the noise. And yet the photos are perfectly sharp. With an analog signal this would have been hopeless. Why does it work with zeros and ones?

## Two ways to say something

| | Analog | Digital |
| Values | any value in between | only certain steps, in the end 0 and 1 |
| Example | record, thermometer with liquid, voice in the air | music file, text message |
| Noise | becomes part of the signal | can be removed |
| Copy | each one a little worse | the thousandth is like the first |

## Why noise loses

!draw 360 260 ; t 60 18 "sent" 14 ; t 180 18 "with noise" 14 ; t 304 18 "repaired" 14 ; c B 3.5 "M14 80Q34 24 54 66T106 60" ; c B 2.5 "M134 82L140 62L146 60L152 40L158 52L164 44L170 66L176 58L184 78L192 70L200 78L208 54L216 66L226 52" ; t 304 62 "impossible" 14 R ; t 304 80 "what was noise?" 12 ; t 180 110 "analog" 14 ; - 10,122 350,122 S 1.5 ; c G 3.5 "M14 200V150H38V200H62V150H86V200H106" ; c G 2.5 "M134 196L138 154L144 160L150 144L156 158L158 204L166 190L174 206L180 192L182 146L190 160L198 150L204 156L206 206L216 192L226 202" ; ~ 132,175 228,175 R 2 ; c G 3.5 "M254 200V150H278V200H302V150H326V200H346" ; t 180 232 "digital: above the red line 1, below 0" 14 | The receiver only has to decide: high or low?

As long as the noise is not so strong that it pushes a 1 below the line, **nothing at all** is lost. And if a bit does flip, there are check bits.

::: Parity: a simple guard
? The sender adds an eighth bit so that the number of ones is always even. You receive 1011001 0 and 1100101 1. Which one was damaged?
First: 4 ones + 0 = 4, even. Second: 4 ones + 1 = 5, odd.
= The second one. It is requested again.
:::

New Horizons used far better codes that can even *repair* wrong bits.

## Bits, bytes, values

n bits can show **2^n** different values.

| Bits | Values | Enough for |
| 1 | 2 | yes / no |
| 3 | 8 | days of the week |
| 7 | 128 | letters, numbers, signs in English |
| 8 (1 byte) | 256 | shades of gray |
| 24 | 16,777,216 | colors of a pixel |

::: How many bits?
? You want to number the 50 states. How many bits do you need?
2^5 = 32 is too few. 2^6 = 64
= 6 bits
:::

::: Binary to decimal and back
? What is 101101? Write 41 in binary.
32 + 8 + 4 + 1 = 45. 41 = 32 + 8 + 1
= 45, and 101001
:::

## Sampling: from a curve to numbers

The voltage of a microphone is measured many times per second and rounded to a step. Two things decide the quality: *how often* and *how finely*.

To catch a tone you must sample more than **twice** per vibration. We hear up to 20,000 Hz. That is why CDs use 44,100 samples per second.

::: File size
? 1 minute, stereo (2 channels), 44,100 samples per second, 16 bits. How many MB?
44,100 × 16 × 2 × 60 = 84,672,000 bits. ÷ 8 = 10,584,000 bytes
= About 10.6 MB. As an MP3 only about 1 MB.
:::

::: What gets lost?
? Is the digital sound exactly the same as the original?
= No. What lies between two steps is rounded. With 65,536 steps no one hears it, but it *is* a loss. A digital copy of the file, however, loses nothing more.
:::

## Bits or bytes? Do not pay 8 times

Speeds are given in mega**bits** (Mb), files in mega**bytes** (MB).

::: Download
? 1,500 MB at 100 Mbps. How long?
1,500 × 8 = 12,000 Mb. 12,000 ÷ 100
= 120 s
:::

## Both sides of the coin

| Advantages | Disadvantages |
| resists noise | rounding when it is recorded |
| perfect copies | perfect copies can be made *illegally*, too |
| encryption | can be hacked, from anywhere |
| compression, search, change | easy to manipulate, hard to notice |
| a library on a thumb drive | formats and devices become outdated |
| | a damaged file may be lost completely |

::: Which will last?
? A stone tablet can be read after 4,000 years. Can you read a floppy disk from 1995?
= Often not: there is no drive, or the program is missing. Digital data live only as long as they are copied again and again.
:::

**Cliff effect:** an analog TV picture got snowy little by little. A digital one is perfect until it suddenly breaks up into blocks. Both behaviors have their uses.

## Evaluate questions

The standard is about judging **questions**. A good one can be answered with data, names what is compared, and says for which purpose.

| Question | Judgment |
| "Is digital better?" | too vague: better for what? |
| "Do people like records?" | opinion, says nothing about storage |
| "How many copies of an X-ray image can be made on film and digitally before a doctor makes more errors?" | testable, relevant |

::: Improve this question
? "Should the hospital go digital?" Make two better questions out of it.
= For example: "How long does it take to find a patient's X-ray in the archive and in the database?" and "How many records were seen by unauthorized persons in hospitals of each kind in the last 5 years?"
:::

::: What data would answer it?
? "Is digital transmission more reliable than analog over long distances?" Describe an experiment.
= Send the same 1,000 letters or tones over cables of different length with the same noise. Count the errors for both kinds. Keep the power of the transmitter the same.
:::

::: A one-sided question
? "Why is digital storage always safer?" What is the problem?
= It already assumes the answer. Neutral: "Under which conditions are digital records safer than paper, and under which not?"
:::

## Try it: the whisper test

Two teams stand 15 m apart with loud music in between. Team A sends a word by *speaking* it quietly. Team B sends it as claps, each letter 5 bits (clap = 1, pause = 0). Compare the errors after 10 words. Then pass a drawing on through 6 people by copying the last copy, once freehand and once as numbers on squared paper. Which one is still like the original?
