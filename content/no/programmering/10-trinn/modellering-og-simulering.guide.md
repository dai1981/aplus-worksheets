## Et lite, juksende utsnitt av verden
Et værvarsel, et dataspill og en klimamodell gjør det samme: velger ut det viktigste, setter regler og lar tida gå i små skritt. Alle modeller er forenklet. Spørsmålet er om de er *nyttige*.
!cycle spørsmål ; modell ; simulering ; sjekk_mot_virkeligheten | Stemmer det ikke, endres modellen, ikke virkeligheten.
## Lemen i tre versjoner
Versjon 1: Hvert år blir det dobbelt så mange.
```py
n = 50
for ar in range(1, 6):
    n = n * 2
    print(ar, n)
---
1 100
2 200
3 400
4 800
5 1600
```
Etter tretti år er det over 50 *milliarder*. Noe mangler.
Versjon 2: Det er plass til 1 000. Veksten bremser når det blir trangt.
```py
n = 50
for ar in range(1, 7):
    n = n + 0.9 * n * (1 - n / 1000)
    print(ar, round(n))
---
1 93
2 168
3 295
4 482
5 706
6 893
```
Versjon 3 kunne hatt med reven, slik at lemenene får topper og bunner. Legg til *én* ting om gangen, ellers vet du ikke hva som gjorde forskjellen.
## Lineært eller eksponentielt?
| År | +20 hvert år | +20 % hvert år |
| 0 | 100 | 100 |
| 5 | 200 | 249 |
| 10 | 300 | 619 |
| 20 | 500 | 3 834 |
I starten ser de like ut. Det er derfor vi undervurderer smitte og gjeld.
## Tilfeldighet
Noen modeller kaster terning. Da må du kjøre dem *mange* ganger og se på fordelingen. Skriv `random.seed(1)` hvis andre skal få nøyaktig samme resultat.
## Hva modellen ikke vet
Skriv alltid ned forutsetningene. «Ingen flytter inn», «alle er like», «tallet 0,9 er gjettet». En pen graf gjør ikke gjetningen sannere.
## Kø i kantina
Tell i fem minutter hvor mange som kommer, og hvor lang tid hver bruker. Simuler køen med tilfeldige ankomster. Prøv én kasse til, eller forskjøvet friminutt. Hva hjelper mest? Gå tilbake og mål på nytt. Hvor godt traff modellen, og hvilken antakelse var svakest?
