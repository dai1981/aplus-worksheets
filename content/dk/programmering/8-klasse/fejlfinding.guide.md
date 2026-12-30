## Tre slags fejl
| Slags | Hvornår? | Som i en opskrift |
| syntaks | før start | »kom piskes ægget« |
| køretid | undervejs | »tag det 13. æg« i en bakke med ti |
| logisk | aldrig besked | salt i stedet for sukker |
Den sidste er værst, for ingen siger noget. Kun *du* kan smage det.
## Find den logiske fejl
```py
def middel(a, b):
    return a + b / 2

print(middel(4, 6))
---
7.0
```
Midt mellem 4 og 6 er 5, ikke 7. Division sker før plus. Ret til `(a + b) / 2`. Du opdagede det kun, fordi du *kendte* svaret på forhånd.
## Print som lommelygte
Sæt `print("i =", i, "sum =", sum)` ind i løkken. Så kan du se, hvor tallene løber af sporet. Fjern linjerne igen bagefter.
## Halvér jagten
Er programmet 60 linjer langt? Skriv en print midt i. Er alt i orden dér, ligger fejlen i sidste halvdel. Seks gange, og du har fundet linjen. Det er samme idé som binær søgning.
!steps 60 ; 30 ; 15 ; 8 ; 4 ; 2 ; 1 | Linjer tilbage at mistænke.
## Forklar det for en and
Programmører har en badeand på bordet. De forklarer koden højt, linje for linje. Midt i sætningen lyder det: »Nå, *dér*.« Anden behøver ikke svare.
## Spørg godt
Skriv til en ven: hvad du ville, hvad der skete, fejlbeskeden ordret og den kortest mulige kode, der viser problemet. Tit finder du selv fejlen, mens du gør koden kortere. AI kan også foreslå en rettelse. Kør den først, når du kan forklare, *hvorfor* den virker.
## Test hjørnerne
::: Test »er gammel nok« med grænsen 15
? Hvilke tal er vigtigst?
14, 15 og 16
Og et mærkeligt: 0
= netop 15 afslører, om der står > eller >=
:::
Et program, der virker for 40, siger intet om 15. Bed en anden om at prøve at ødelægge dit program, og tak for hver fejl.
