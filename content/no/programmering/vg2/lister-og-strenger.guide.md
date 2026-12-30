## Velg beholder etter spørsmålet
| Spørsmål | Struktur | Tid for oppslag |
| hva er på plass 5? | liste | konstant |
| er x med? | mengde | konstant |
| hva hører til nøkkel k? | ordbok | konstant |
| er x med i lista? | liste | vokser med lengden |
Bytter du liste til mengde i en «har vi vært her før»-test, kan et program gå fra minutter til millisekunder.
## Utsnitt
```py
s = "programmering"
print(s[3:7], s[:3], s[-4:], s[::-1], s[::3])
---
gram pro ring gniremmargorp pgmrg
```
Sluttindeksen er ikke med, så lengden er rett og slett slutt − start.
## Listebygging
```py
maling = ["3,2", "", "4,1", "feil", "2,9"]
def les(t):
    try:
        return float(t.replace(",", "."))
    except ValueError:
        return None
rene = [v for v in (les(t) for t in maling) if v is not None]
print(rene, round(sum(rene) / len(rene), 2))
---
[3.2, 4.1, 2.9] 3.4
```
Slik ser virkelige måledata ut. Tell alltid hvor mange du *forkastet*, og oppgi det.
## Fella med todimensjonale lister
```py
r = [[0] * 3] * 2
r[0][0] = 9
print(r)
r = [[0] * 3 for _ in range(2)]
r[0][0] = 9
print(r)
---
[[9, 0, 0], [9, 0, 0]]
[[9, 0, 0], [0, 0, 0]]
```
Den første har to navn på *samme* rad.
## Strenger kan ikke endres
Å lime tusenvis av biter med + lager en ny streng hver gang. Samle dem i en liste, og bruk `"".join(biter)`.
## Data til bilde
```
import pandas as pd
d = pd.read_csv("bergen.csv", sep=";", decimal=",")
d.groupby("maned")["nedbor"].median().plot(kind="bar")
```
Norske filer bruker ofte semikolon og desimalkomma. Glemmer du `decimal`, blir kolonnen tekst, og ingenting stemmer.
## Fra rådata til påstand
Hent timesdata for én værstasjon gjennom et år. Finn hull, umulige verdier og dobbelte rader. Dokumenter hvert valg i en logg. Lag to figurer som svarer på *ett* spørsmål. La en medelev kjøre koden på sin maskin: Får hen samme tall?
