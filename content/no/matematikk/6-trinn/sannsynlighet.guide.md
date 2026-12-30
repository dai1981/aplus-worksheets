## Regn ut før du prøver
Når alle utfall er like sannsynlige, er sannsynligheten **gunstige delt på mulige**. Den kan skrives som brøk, desimaltall eller prosent.
| Hendelse med én terning | Brøk | Prosent |
| en sekser | {1/6} | omtrent 17 % |
| minst 3 | {4/6} | omtrent 67 % |
| ikke en sekser | {5/6} | omtrent 83 % |
«Minst 3» tar med treeren. Skriv opp utfallene hvis du er i tvil: 3, 4, 5, 6.
## To terninger
Tegn et rutenett på 6 ganger 6. Det er 36 utfall. Hvor mange gir summen 7? 1+6, 2+5, 3+4, 4+3, 5+2, 6+1. Seks: {6/36} = {1/6}.
| Sum | 2 og 12 | 3 og 11 | 4 og 10 | 5 og 9 | 6 og 8 | 7 |
| Måter | 1 hver | 2 hver | 3 hver | 4 hver | 5 hver | 6 |
(3, 4) og (4, 3) er to ulike utfall. Tenk at den ene terningen er rød og den andre blå.
## Det motsatte er ofte enklest
Hva er sannsynligheten for *minst én* kron på to kast? Fire utfall: KK, KM, MK, MM. Bare MM er uten kron. 1 − {1/4} = {3/4}.
## Simulering
Å kaste 1000 ganger for hånd tar en time. Et program gjør det på et blunk:
```
treff = 0
gjenta 1000 ganger
  hvis tilfeldig tall 1 til 6 er 6
    treff = treff + 1
skriv treff
```
Du får rundt 167, men ikke akkurat det samme hver gang. Dette kalles **relativ frekvens** når du deler på 1000.
::: Skålen med drops
? 12 drops: 5 røde, 4 gule og 3 grønne. Du tar én, spiser den, og tar en til. Den første var rød. Hva er sannsynligheten for at den neste er rød?
4 røde igjen av 11.
= {4/11}
:::
## Risiko
Risiko handler både om *hvor ofte* noe skjer og *hvor alvorlig* det er. Å falle på sykkel er vanlig. En hodeskade er sjelden, men alvorlig. Derfor hjelm.
## Rettferdig poengsystem
Lag et spill med to terninger der den ene vinner på summene 2–5 og 10–12 og den andre på 6–9. Den første har flest tall. Tell måtene: 16 mot 20. Forandre reglene slik at det blir helt rettferdig, og prøv det ut 50 ganger.
