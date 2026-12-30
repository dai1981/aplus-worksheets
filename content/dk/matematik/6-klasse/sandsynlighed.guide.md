## Teori og eksperiment
**Teoretisk** sandsynlighed regner du ud, før du kaster: {1/6} for en sekser. **Eksperimentel** (eller *statistisk*) finder du bagefter: 14 seksere i 60 kast er {14/60}, cirka 23 %. Efter 6.000 kast ligger de to næsten altid tæt på hinanden. Det kaldes *de store tals lov*.
!trend 0 5 30 60:23 120:20 300:14 600:18 1200:16 6000:17 | Procent seksere. Tallet falder til ro omkring 16,7 %.
## Eller, og, ikke
| Ord | Eksempel | Sandsynlighed |
| *eller* | 1 eller 5 på en terning | {1/6} + {1/6} = {1/3} |
| *ikke* | ikke en sekser | 1 − {1/6} = {5/6} |
| *og* | krone og krone | {1/2} · {1/2} = {1/4} |
*Eller* lægger man sammen, når de to ikke kan ske samtidig. *Og* ganger man, når de ikke påvirker hinanden.
!ptree P:1/2 K:1/2 ; P:1/2 K:1/2 ; P:1/2 K:1/2 | To kast med en mønt.
## Uden at lægge tilbage
::: To kugler
? 3 røde og 2 blå. Du tager to uden at lægge tilbage. Hvad er chancen for to røde?
Første: {3/5}
Anden: nu 2 røde ud af 4: {2/4}
{3/5} · {2/4} = {6/20}
= {3/10}
:::
## Udfaldsrum
Skriv *alle* muligheder ned: PP, PK, KP, KK. Der er fire, ikke tre. Én plat og én krone kan ske på to måder, så chancen er {2/4}. Den franske matematiker d’Alembert sagde engang {1/3}, og han tog fejl.
## Er spillet rimeligt?
Du betaler 5 kr. for et kast. Sekser giver 20 kr. På 60 kast betaler du 300 kr. og får cirka 10 · 20 = 200 kr. Boden vinder. Sådan er alle spil i et kasino bygget.
## Tjek summen
Alle udfald tilsammen skal give 1. Gør de ikke det, har du glemt et.
## Skriv svaret, som opgaven beder om
{1/3} er cirka 33 %, og 0,33 er kun næsten det samme.
## Lad computeren kaste
I regnearket giver `=SLUMPMELLEM(1;6)+SLUMPMELLEM(1;6)` summen af to terninger. Kopiér 1.000 gange, og tæl summen 7. Du får omkring 167. Hvad er chancen for summen 2? Cirka 28 ud af 1.000.
