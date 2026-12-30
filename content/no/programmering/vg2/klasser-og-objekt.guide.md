## Data og oppførsel på samme sted
En planet har posisjon, fart og masse, og den kan flytte seg. Med fem lister må du passe på at indeks 3 betyr samme planet overalt. Med objekter er det umulig å blande.
```py
class Legeme:
    antall = 0
    def __init__(self, x, v, m):
        self.x, self.v, self.m = x, v, m
        Legeme.antall += 1
    def flytt(self, kraft, dt):
        self.v += kraft / self.m * dt
        self.x += self.v * dt
    def energi(self):
        return 0.5 * self.m * self.v ** 2

a = Legeme(0, 0, 2)
b = Legeme(10, -1, 1)
for _ in range(3):
    a.flytt(4, 0.5)
print(a.x, a.v, a.energi(), Legeme.antall)
---
3.0 3.0 9.0 2
```
| | Hører til | Eksempel |
| attributt på objekt | hver for seg | self.x |
| attributt på klasse | alle deler | antall |
| metode | kalles på objektet | a.flytt(…) |
`self` er bare objektet før punktumet. `a.flytt(4, 0.5)` er egentlig `Legeme.flytt(a, 4, 0.5)`.
## To navn, ett objekt
`c = a` lager ikke et nytt legeme. Endrer du c.x, endres a.x. Bruk `copy.copy` hvis du trenger en ekte kopi.
## Beskytt tilstanden
En bankkonto bør ikke la hvem som helst skrive `konto.saldo = 10**9`. Et navn som begynner med understrek, `_saldo`, betyr «ikke rør utenfra». Metoder kan nekte ugyldige endringer. Det heter **innkapsling**.
## Arv, og når du bør la være
```py
class Agent:
    def __init__(self, energi):
        self.energi = energi
    def steg(self):
        self.energi -= 1
class Rev(Agent):
    def steg(self):
        super().steg()
        self.energi -= 1
r, h = Rev(10), Agent(10)
for d in (r, h):
    d.steg()
print(r.energi, h.energi)
---
8 9
```
Samme kall, ulik oppførsel: **polymorfi**. Løkka trenger ikke å vite hva slags dyr det er.
Spør «*er* en rev en agent?» (arv) eller «*har* bilen en motor?» (sammensetning). Det siste er oftere riktig.
## Agentmodell av Finnmarksvidda
Lag klassene Lav, Rein og Jerv på et rutenett. Hver har `steg()`. Kjør 500 tidssteg, og logg antallet. Finn et sett parametere der alle tre overlever. Endre så én ting, for eksempel vinterens lengde. Hvilke påstander om virkeligheten kan du *ikke* støtte med modellen?
