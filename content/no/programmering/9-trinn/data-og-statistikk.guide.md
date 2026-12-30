## Hvem tjener mest på gjennomsnittet?
I et borettslag tjener ni personer 500 000 kr og én 15 millioner. Gjennomsnittet er 1,95 millioner. *Ingen* tjener i nærheten av det. Medianen er 500 000 og forteller mer.
```py
from statistics import mean, median
inntekt = [500] * 9 + [15000]
print(mean(inntekt), median(inntekt))
---
1950 500.0
```
Statistisk sentralbyrå oppgir derfor ofte medianinntekt.
| Mål | Svarer på | Følsomt for uteliggere |
| gjennomsnitt | hva om alle fikk likt? | ja |
| median | hvem står midt i køen? | nei |
| typetall | hva er vanligst? | nei |
| variasjonsbredde | hvor langt fra lavest til høyest? | svært |
## Rensk før du regner
Ekte data er skitne: tomme celler, «ca. 5», komma og punktum om hverandre, en person på 1 700 år. Bestem hva du gjør med dem, og *skriv det ned*. Å slette tall som ikke passer med hypotesen, er juks.
## Lås referansen
Prisen uten moms står i B2, momssatsen i F1. `=B2*(1+$F$1)` kan dras nedover. Glemmer du dollartegnene, leter rad 3 etter momsen i F2, som er tom, og alt blir «riktig» uten feilmelding. Det er den farligste typen feil.
## Diagrammer som lurer
!trend 0 20 100 jan:52 feb:54 mar:53 apr:56 mai:57 | Brukere i tusen, med aksen fra 0: svak økning.
Starter aksen på 50, ser det ut som en eksplosjon. Sjekk alltid hvor y-aksen begynner, og hvor lang perioden er.
## Sammenheng er ikke årsak
Issalg og drukning øker samtidig. Isen er uskyldig. *Sommeren* er årsak til begge.
## Hent ekte tall
Last ned temperatur for en by gjennom ett år fra Norsk klimaservicesenter som CSV. Finn varmeste og kaldeste måned, medianen og antall dager under null. Lag ett diagram som svarer på et spørsmål du har formulert *før* du så tallene. Hva kan dataene ikke fortelle?
