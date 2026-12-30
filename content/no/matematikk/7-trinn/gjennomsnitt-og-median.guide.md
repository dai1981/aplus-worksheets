## Hvilket tall representerer oss?
Skostørrelsene i ei gruppe er 36, 37, 37, 38, 38, 38, 39, 40 og 47.
| Mål | Verdi | Hva det sier |
| gjennomsnitt | omtrent 38,9 | jevn fordeling av summen |
| median | 38 | halvparten har større eller lik |
| typetall | 38 | den vanligste |
| variasjonsbredde | 11 | avstanden fra minst til størst |
Skobutikken bryr seg om typetallet. Den som skal kjøpe én størrelse støvler «til alle», har et umulig oppdrag.
!prikkdiagram 36 37 37 38 38 38 39 40 47 | 47 ligger langt fra de andre. Det heter en *uteligger*.
## Ta bort uteliggeren
Uten 47 blir snittet 303 : 8, altså omtrent 37,9. Medianen er fortsatt 38. Gjennomsnittet er følsomt, medianen er robust.
Men ikke fjern et tall bare fordi det er plagsomt. Er det feilmålt, eller er det en person med store føtter?
## Gjennomsnitt fra frekvenstabell
| Mål i kampen | 0 | 1 | 2 | 3 | 4 |
| Antall kamper | 3 | 5 | 6 | 4 | 2 |
Mål til sammen: 0 + 5 + 12 + 12 + 8 = 37. Kamper: 20. Snitt: 1,85. En vanlig feil er å dele på 5, antall *kolonner*.
Medianen ligger mellom kamp 10 og 11. De tre første ga 0, de fem neste 1, og så kommer toerne. Median: 2.
::: Snitt av snitt
? 7A (20 elever) samlet i snitt 60 kr hver, og 7B (30 elever) 40 kr. Hva er snittet for alle?
20 · 60 + 30 · 40 = 1200 + 1200 = 2400
2400 : 50 = 48
= 48 kr, ikke 50 kr
:::
Den største klassen drar snittet mot seg.
## Program som regner
```
tall = [36, 37, 37, 38, 38, 38, 39, 40, 47]
sum = 0
for t i tall
  sum = sum + t
skriv sum / lengden av tall
```
Endre programmet slik at det også finner største og minste verdi.
## Lag tall etter bestilling
Finn fem hele tall der gjennomsnittet er 10, medianen 8 og typetallet 7. Hvor mange løsninger finner du? Lag deretter en bestilling som er *umulig*, og la en medelev bevise at den er det.
