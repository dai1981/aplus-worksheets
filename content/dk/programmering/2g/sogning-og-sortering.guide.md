## O fortæller om formen
| n | log₂ n | n · log₂ n | n² |
| 100 | 7 | 664 | 10.000 |
| 10.000 | 13 | 133.000 | 100 mio. |
| 1.000.000 | 20 | 20 mio. | 1 billion |
Ved 100 er alt hurtigt. Ved en million er forskellen et sekund mod *flere timer*. Konstanter tæller ikke med i O, men de gør i virkeligheden, og derfor bruger mange biblioteker indsættelse til små stykker.
::: Fra måling til orden
? 1.000 elementer: 0,2 s. 2.000 elementer: 0,8 s
0,8 : 0,2 = 4
Dobbelt input giver fire gange tiden
= O(n²)
:::
## Fletning i to trin
```py
def flet(a, b):
    ud = []
    while a and b:
        ud.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
    return ud + a + b

print(flet([2, 7, 9], [1, 7, 8]))
---
[1, 2, 7, 7, 8, 9]
```
Halver, indtil hver bunke har ét kort. Et kort er altid sorteret. Flet så opad. Der er log₂ n lag, og hvert lag rører alle n kort. *Deraf* n · log n.
## Værst og bedst
Indsættelse på en liste, der *næsten* er sorteret, er tæt på O(n). Boble kan også stoppe tidligt, hvis en runde ingen bytninger giver. Nævn altid, hvilket tilfælde du taler om.
## Er det værd at sortere først?
Sortering koster n · log n, og så koster hvert opslag log n. Skal du kun slå op én gang, er lineær søgning billigst. Skal du slå op tusind gange, er sorteringen tjent hjem for længst.
## Sortér efter noget andet
```py
elever = [("Ida", 7), ("Bo", 12), ("Ali", 7)]
print(sorted(elever, key=lambda e: -e[1]))
---
[('Bo', 12), ('Ida', 7), ('Ali', 7)]
```
`key` siger, *hvad* der skal sammenlignes. Ida står før Ali, fordi sorteringen er stabil: Lige elementer beholder deres indbyrdes rækkefølge.
## Mål det selv
Brug `time.perf_counter()` før og efter, kør ti gange, og tag medianen. Første kørsel er tit langsom. Tegn n mod tid, og sammenlign med din teori.
