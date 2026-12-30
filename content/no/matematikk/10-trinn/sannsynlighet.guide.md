## Krysstabell
Av 120 elever trener 72 fast. 45 av dem spiser frokost hver dag. Av dem som ikke trener, spiser 21 frokost.
| | Frokost | Ikke | Sum |
| Trener | 45 | 27 | 72 |
| Trener ikke | 21 | 27 | 48 |
| Sum | 66 | 54 | 120 |
- P(trener) = {72/120} = 0,60
- P(trener *og* frokost) = {45/120} = 0,375
- P(frokost *når* vi vet at eleven trener) = {45/72} = 0,625
Den siste er **betinget**. Nevneren krymper til dem vi vet noe om.
## Er de uavhengige?
Frokost i alt: 55 %. Blant dem som trener: 62,5 %. Tallene er ulike, så hendelsene er *ikke* uavhengige her. Men tabellen sier ikke hva som er årsak.
## Venndiagram i tall
30 elever: 18 har kjæledyr, 14 har søsken på skolen, 8 har begge. Bare dyr: 10. Bare søsken: 6. Verken eller: 30 − 10 − 6 − 8 = 6.
::: Trekke uten å se
? En skuff har 6 svarte og 4 grå sokker. Du tar to. Hva er sjansen for et par i samme farge?
Svart, svart: {6/10} · {5/9} = {30/90}
Grå, grå: {4/10} · {3/9} = {12/90}
= {42/90} = {7/15}, rundt 47 %
:::
## Forventet verdi
Et lodd koster 50 kr. Sjansen er {1/100} for 2 000 kr og {1/20} for 100 kr. 0,01 · 2000 + 0,05 · 100 = 25 kr. I lengden får du igjen halvparten.
## Simulering med program
```
par = 0
gjenta 10000 ganger
  trekk 2 av [S,S,S,S,S,S,G,G,G,G]
  hvis de er like
    par = par + 1
skriv par / 10000
```
Ligger svaret nær 0,47? Bruk samme idé på spørsmål du ikke klarer å regne ut.
## Les tabellen som en setning
«Av alle som trener, er det 62,5 % som spiser frokost» er noe annet enn «av alle som spiser frokost, trener …». Den andre er {45/66}, omtrent 68 %. Rekkefølgen i setningen bestemmer nevneren. Avisoverskrifter bytter ofte om på de to.
## Risiko på ordentlig
Finn to risikoer i hverdagen som folk frykter ulikt, for eksempel fly og elsparkesykkel. Hvilke tall finnes, og per hva: reise, kilometer eller time? Vis hvordan valget av nevner endrer hvem som virker farligst.
