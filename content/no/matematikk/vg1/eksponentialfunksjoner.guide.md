## C og a
f(x) = C · aˣ. **C** er verdien når x = 0, for a⁰ = 1. **a** er vekstfaktoren per enhet av x.
| a | Betyr |
| 1,08 | øker 8 % per enhet |
| 0,92 | minker 8 % per enhet |
| 2 | dobles |
| 1 | konstant |
!fn -3 5 0 10 1 2 2*1.4^x ~8*0.7^x .A,0,2 .B,0,8 | Vekst (heltrukken) og nedgang (stiplet). Begge har x-aksen som asymptote.
## Finn funksjonen fra to punkter
Gjennom (0, 50) og (3, 86,4): C = 50, og a³ = 86,4 : 50 = 1,728. a er *tredjeroten*: 1,2. Dermed f(x) = 50 · 1,2ˣ. Deler du 0,728 på 3, får du 24 % i stedet for 20 %.
Er ikke x = 0 med, del de to verdiene på hverandre. Da forsvinner C.
## Bytt tidsenhet
Dobling hver 6. time: N(t) = N₀ · 2^(t/6), med t i timer. Etter ett døgn: 2⁴ = 16 ganger så mye. Vekstfaktoren per time er 2^(1/6) ≈ 1,12.
::: Karbon-14
? Halveringstida er rundt 5 730 år. Hvor stor andel er igjen etter 2 000 år?
0,5^(2000/5730) = 0,5^(0,349)
= Omtrent 0,785, altså 78,5 %
:::
## Når er den lik et tall?
50 · 1,2ˣ = 200 gir 1,2ˣ = 4. I 1T løser du dette grafisk, med CAS eller ved å prøve deg fram: x ≈ 7,6. Logaritmer kommer i R1.
## Lineær mot eksponentiell
Differensene er konstante i den ene, forholdene i den andre. Over kort tid likner de. Over lang tid vinner den eksponentielle alltid, uansett hvor liten prosenten er.
## Modellen har en slutt
Fra 1970 til i dag har antall transistorer på en brikke i lange perioder doblet seg omtrent annethvert år. Ingen eksponentiell vekst fortsetter for alltid i en begrenset verden. Skriv når og hvorfor modellen må brytes.
## Kjøl ned en kopp
Mål temperaturen i varmt vann hvert femte minutt i 40 minutter. Trekk fra romtemperaturen, og tilpass en eksponentialfunksjon til *forskjellen*. Hvorfor virker ikke modellen på selve temperaturen? Forutsi temperaturen etter to timer, og mål om du traff.
