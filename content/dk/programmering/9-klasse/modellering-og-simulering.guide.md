## Et kort er en løgn, der hjælper
Metrokortet lyver om afstande, men siger sandheden om *rækkefølge*. Enhver model vælger noget fra. Spørg altid: Hvad er udeladt, og betyder det noget for *mit* spørgsmål?
## Et rygte i skolen
```py
kender = 5
for dag in range(1, 6):
    kender = min(600, kender * 3)
    print(dag, kender)
---
1 15
2 45
3 135
4 405
5 600
```
Uden `min(600, …)` ville 1.215 kende rygtet på dag 5 i en skole med 600. Virkeligheden har *lofter*, og modellen skal have dem med.
!graph 100 600 1:15 2:45 3:135 4:405 5:600 | Langsomt, eksplosivt og så stop.
## Lineær eller eksponentiel?
| | Dag 1 | 2 | 3 | 4 |
| +20 pr. dag | 20 | 40 | 60 | 80 |
| · 3 pr. dag | 3 | 9 | 27 | 81 |
De mødes på dag 4. På dag 6 er det 120 mod 729. Vores hjerner gætter næsten altid *for lavt* på den sidste slags.
## Lad tilfældet kaste
```py
import random
random.seed(1)
kast = [random.randint(1, 6) for _ in range(6000)]
print(900 < kast.count(6) < 1100)
---
True
```
Med 6.000 kast ligger antallet af seksere tæt på 1.000. Med 6 kast kan alt ske. Jo flere forsøg, jo roligere resultat.
## Digital tvilling
Et hospital kan prøve ny vagtplan på en model af skadestuen, før rigtige patienter mærker det. Men er modellen bygget på data fra en rolig sommer, siger den ikke meget om influenza i februar. Skriv altid *forudsætningerne* ved siden af resultatet, så andre kan være uenige på et ordentligt grundlag.
## Kontrollér mod virkeligheden
DMI kører den samme udsigt mange gange med lidt forskellige starttal. Er kørslerne enige, er vejret til at stole på. Spreder de sig, skriver man »usikkert«. Lav din egen: Skift ét tal i rygtemodellen med 10 %, og se, hvor meget svaret flytter sig.
