## Forventet eller uventet?
At brukeren skriver «tolv», er forventet. At lista er tom midt i beregningen, er en *feil i programmet*. Det første håndteres vennlig. Det andre skal krasje høyt, så du finner det.
```py
def les_tall(t):
    try:
        v = float(t.replace(",", "."))
    except ValueError:
        return None, "ikke et tall"
    else:
        return v, "ok"
    finally:
        print("lest:", t)
print(les_tall("2,5"))
print(les_tall("to"))
---
lest: 2,5
(2.5, 'ok')
lest: to
(None, 'ikke et tall')
```
| Del | Kjører når |
| try | alltid først |
| except | bare ved akkurat den feilen |
| else | bare uten feil |
| finally | uansett, til opprydding |
## Den farligste linja
`except: pass` svelger alt, også skrivefeil i ditt eget program. Simuleringen gir pene, gale tall. Fang så *smalt* som mulig.
## Si fra selv
```py
def halveringstid(k):
    if k <= 0:
        raise ValueError(f"k må være positiv, fikk {k}")
    return 0.693 / k
try:
    halveringstid(-2)
except ValueError as e:
    print(e)
---
k må være positiv, fikk -2
```
Feil tidlig og tydelig. En negativ halveringstid ville ellers dukket opp tre moduler senere uten forklaring.
## Åpne trygt
`with open("data.csv") as f:` lukker fila selv om noe går galt inni.
## Systematisk feilsøking
1. Lag et *minste* eksempel som gir feilen.
2. Halver: Er dataene riktige midt i programmet?
3. Bruk debuggerens stoppunkt med vilkår: stopp når `v > 1000`.
4. Skriv en test som feiler. Rett koden. La testen bli.
Git kan finne *hvilken endring* som innførte feilen, ved binærsøk i historien.
## Feil i modeller
Koden kan være feilfri og modellen gal. Test mot kjente tilfeller: Uten luftmotstand skal svaret stemme med formelen. Halver dt: Endrer svaret seg, var steget for stort. Er energien bevart? **Verifisering** spør om vi løser likningen riktig. **Validering** spør om det er riktig likning.
## Kaosdag
Gi en medelev programmet ditt og oppgaven å få det til å krasje eller gi galt svar på ti minutter: tom fil, negative tall, æøå, enorm verdi. Logg alt. Sorter i «håndter», «avvis» og «umulig». Rett de tre verste, med test for hver.
