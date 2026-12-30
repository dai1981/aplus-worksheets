## Fra navneord til klasse
»Et **bibliotek** har **bøger**. En **låner** kan *låne* og *aflevere*.« Navneord bliver til klasser eller attributter, udsagnsord til metoder. Sådan begynder et klassediagram.
| Bog |
| titel, forfatter, udlånt |
| lån(), aflever() |
```py
class Bog:
    def __init__(self, titel):
        self.titel = titel
        self.udlånt = False

    def lån(self):
        if self.udlånt:
            return "allerede udlånt"
        self.udlånt = True
        return "god læselyst"

a = Bog("Pelle Erobreren")
b = Bog("Babettes gæstebud")
print(a.lån(), "|", a.lån(), "|", b.udlånt)
---
god læselyst | allerede udlånt | False
```
a og b deler *opskrift*, ikke tilstand.
## Hvad er self?
`a.lån()` er en pænere måde at skrive `Bog.lån(a)` på. self er altså bare a. Glemmer du self i definitionen, brokker Python sig over, at der kom ét argument for meget.
## Beskyt data
Kan alle skrive `konto.saldo = 1000000`, er banken lukket i morgen. Lad *metoden* bestemme:
::: Regler, metoden hæv skal passe på
? Hvad må ikke ske?
Beløbet må ikke være negativt
Saldoen må ikke blive for lav
= tjek begge, før saldo ændres
:::
I Python viser en understregning, `_saldo`, at andre skal holde fingrene væk. Det hedder **indkapsling**.
## Delt eller egen?
Står en liste direkte under `class` og ikke i `__init__`, deles den af alle objekter. Så dukker Emmas bøger op hos Noah.
## Hvornår uden klasser?
Er der kun data og ingen regler, er en ordbog nok. Er der kun én handling, er en funktion nok. Klasser betaler sig, når tilstand og regler hører sammen, og der er *flere* af slagsen.
