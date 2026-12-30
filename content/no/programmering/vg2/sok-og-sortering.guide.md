## Vekst slår maskin
En gammel mobil med O(n log n) slår en superdatamaskin med O(n²) når n blir stor nok. **O-notasjon** glemmer konstanter og beholder formen.
| n | log₂ n | n log₂ n | n² |
| 1 000 | 10 | 10 000 | 1 000 000 |
| 1 000 000 | 20 | 20 000 000 | 10¹² |
!fn 0 20 0 100 5 20 x^2@0:10 ~x*log(x+1)/log(2) | n² (heltrukket) mot n · log n (stiplet).
Når n dobles: O(n) dobles, O(n²) firedobles, O(log n) får *ett* steg til. Slik kjenner du dem igjen i målinger.
## Analyser selv
```py
def par_med_sum(a, mal):
    sett = set()
    for x in a:
        if mal - x in sett:
            return mal - x, x
        sett.add(x)
    return None
print(par_med_sum([8, 3, 11, 5, 14], 16))
---
(11, 5)
```
Den opplagte løsningen prøver alle par: O(n²). Denne går gjennom *én* gang. Prisen er minne. Slik bytte mellom tid og plass går igjen overalt.
## Fletting
```py
def flett(a):
    if len(a) < 2:
        return a
    m = len(a) // 2
    v, h = flett(a[:m]), flett(a[m:])
    ut = []
    while v and h:
        ut.append(v.pop(0) if v[0] <= h[0] else h.pop(0))
    return ut + v + h
print(flett([5, 2, 9, 1, 5, 6]))
---
[1, 2, 5, 5, 6, 9]
```
log n nivåer, n arbeid på hvert. Bruken av <= gjør den **stabil**: Like elementer beholder rekkefølgen. Det er viktig når du sorterer først på navn, så på klasse.
## Pålitelighet
Hvordan vet du at den er riktig? **Løkkeinvariant**: «ut er alltid sortert, og alt i ut er mindre enn resten». Sann før, under og etter. I tillegg: Test tom liste, ett element, alle like, allerede sortert og tusen tilfeldige mot `sorted()`.
## Beste, verste, vanlige
Innsetting er O(n) på nesten sortert og O(n²) på baklengs. Kvikksortering er rask i snitt, men dårlig hvis pivoten velges uheldig. Spør alltid: *Hvordan ser mine data ut?*
## Mål og modeller
Ta tida på boble, innsetting, fletting og `sorted` for n = 1 000, 2 000, 4 000, 8 000. Plott lg t mot lg n. Stigningen er eksponenten. Hvor nær 1 og 2 kommer du? Bruk modellen til å *forutsi* tida for n = 100 000, og sjekk én av dem.
