## Gæt et tal
Tænk på et tal fra 1 til 100. Din ven må spørge »større eller mindre?«. Gætter hun 50, så 25 eller 75, er hun færdig på højst *syv* gæt. Det er **binær søgning**.
!cells 3 8 12 19* 27 33 41 / 27 33* 41 / 41* | Søg 41 i syv sorterede tal: midten er 19, så 33, så 41. Tre kig.
| Antal | Lineær, værst | Binær, værst |
| 100 | 100 | 7 |
| 1.000 | 1.000 | 10 |
| 1.000.000 | 1.000.000 | 20 |
Fordobler du listen, koster det kun *ét* kig mere.
## Sortér en hånd kort
- **Indsættelse:** Tag et kort ad gangen, og stik det ind det rigtige sted. Sådan gør de fleste.
- **Udvælgelse:** Find det mindste, læg det først. Gentag.
- **Boble:** Byt naboer, der står forkert. Det største bobler op.
- **Fletning:** Del bunken, sortér halvdelene, og flet to sorterede bunker.
Tag tid på hver metode med ti kort, og bagefter med et helt spil. Fletning føles dum ved ti og genial ved 52.
## Tæl arbejdet
::: Boble mod fletning
? 1.000 navne
Boble: cirka 1.000 · 1.000 : 2 = 500.000 sammenligninger
Fletning: cirka 1.000 · 10 = 10.000
= 50 gange mindre arbejde
:::
## Skriv den selv
```py
def find(t, x):
    lav, høj = 0, len(t) - 1
    while lav <= høj:
        m = (lav + høj) // 2
        if t[m] == x: return m
        if t[m] < x: lav = m + 1
        else: høj = m - 1
    return -1

print(find([3, 8, 12, 19, 27], 27), find([3, 8, 12], 5))
---
4 -1
```
−1 betyder »findes ikke«. Prøv at glemme `+ 1`. Så kan løkken gå i stå på samme sted for evigt.
## Kan du stole på rækkefølgen?
Sortér elever efter klasse, så de *beholder* rækkefølgen efter navn inden for klassen. En sortering, der gør det, kaldes **stabil**. Pythons `sorted()` er stabil. Det mærker du først den dag, det mangler.
## Er det værd at sortere?
Skal du kun finde ét navn én gang, så søg bare forfra. Skal du slå op hele dagen, så sortér først. En telefonbog er sorteret efter navn, og derfor er den håbløs, hvis du kun kender *nummeret*.
