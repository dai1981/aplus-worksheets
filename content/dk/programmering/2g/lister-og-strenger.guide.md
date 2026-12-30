## Slicing på én linje
!cells B o r n h o l m | s[0:4] er Born, s[4:] er holm.
```py
s = "Bornholm"
print(s[:4], s[4:], s[-1], s[::2], s[::-1])
---
Born holm m Brhl mlohnroB
```
Reglen: med fra start, *ikke* med stop. Så er længden bare stop minus start.
## Sagen om de to lister
```py
a = [1, 2, 3]
b = a
c = a[:]
a.append(4)
print(b, c)
---
[1, 2, 3, 4] [1, 2, 3]
```
b er et ekstra navneskilt på samme kasse. c er en ny kasse. Ved lister *inde i* lister skal du bruge `copy.deepcopy`.
## Byg nyt i stedet for at rette
```py
priser = [40, 125, 60, 200]
dyre = [p for p in priser if p > 100]
med_moms = [round(p * 1.25) for p in priser]
print(dyre, med_moms)
---
[125, 200] [50, 156, 75, 250]
```
Læs den bagfra: *for hvert p, hvis betingelsen holder, giv mig dette*. Fjern aldrig elementer fra en liste, mens du løber igennem den, for så springer du nogle over.
## Vælg struktur
| Behov | Brug |
| rækkefølge, dubletter | liste |
| må ikke ændres, fx koordinater | tupel |
| opslag på navn | ordbog |
| »har jeg set den før?« | mængde (set) |
Opslag i en liste på en million kan kræve en million kig. I en mængde er det i praksis ét.
## Tabeller
`karakterer[2][0]` er række 2, kolonne 0. Ligner det en database? En liste af ordbøger, `[{"navn": "Ida", "klasse": "2.x"}]`, er næsten en tabel, og SQL’s `SELECT navn WHERE klasse = ’2.x’` svarer til en list comprehension med if.
## Tekst til liste og tilbage
`"a;b;c".split(";")` giver tre stykker, og `"-".join(["a", "b"])` sætter sammen med bindestreg. Sådan læses en CSV-fil. Husk `strip()` til at fjerne mellemrum og linjeskift i enderne.
## Danske bogstaver
`sorted(["å", "ø", "æ"])` giver rækkefølgen å, æ, ø, for Python sorterer efter tegnets *nummer* i Unicode. Alfabetisk er det forkert på dansk. En rigtig app skal bruge sproglige regler.
