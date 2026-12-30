## Tegn før du koder
!chart Start ; /Læs_alder ; ?alder_≥_18 => Vis_voksenpris => Vis_ungepris ; End | Diagrammet kan diskuteres med en, der aldrig har kodet.
Til den mundtlige prøve er diagrammet guld: Du kan forklare *ideen* uden at fortabe dig i syntaks.
## Rækkefølgen i elif
```py
def pris(alder):
    if alder < 12: return 0
    elif alder < 18: return 45
    elif alder >= 67: return 60
    else: return 90

print(pris(11), pris(12), pris(66), pris(67))
---
0 45 90 60
```
Test altid *på* grænserne. Hvem er dyrest: en på 66 eller en på 67?
## Indlejrede løkker
```py
for r in range(1, 4):
    print("*" * r, end=" ")
print()
n = 0
for a in range(5):
    for b in range(a):
        n += 1
print(n)
---
* ** *** 
10
```
Den indre løkke kører 0, 1, 2, 3 og 4 gange. Svaret er altså 10 og *ikke* 25. Læs altid, om den indre grænse afhænger af den ydre.
## break, continue eller flag?
| Ord | Gør |
| break | forlader løkken |
| continue | springer til næste omgang |
`while True` med ét tydeligt `break` er fint til at spørge, indtil svaret er gyldigt. Fire breaks i samme løkke er et tegn på, at den skal deles op.
## Stopper den altid?
Find noget, der bliver *mindre* hver gang og ikke kan blive ved. I `while n > 0: n = n // 2` er det n. I `while x != 1.0: x += 0.1` kan den springe forbi, for decimaltal rammer sjældent præcist. Brug `<` i stedet for `!=`.
## Tidlig udgang
I stedet for fire lag if inde i hinanden kan funktionen sige fra med det samme: `if not billet: return "ingen adgang"`. Resten af koden behøver så kun handle om det normale tilfælde. Læs dine egne programmer igennem, og find det sted, der er rykket længst ind. Kan det blive fladere? Mennesker læser flad kode med færre fejl.
## Use, modify, create
Kør et program, forudsig, ret én linje, og lav så dit eget. Metoden hører til i informatik C og er god at nævne i sin logbog.
