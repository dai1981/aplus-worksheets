## Ein Bauplan, viele Kühe
```py
class Kuh:
    def __init__(self, name, liter=0):
        self.name = name
        self.liter = liter
    def melken(self, menge):
        self.liter += menge
        return self.liter

a = Kuh("Flora")
b = Kuh("Bella", 12)
a.melken(9)
a.melken(8)
print(a.liter, b.liter)
---
17 12
```
Beide Objekte haben dieselben **Attribute**, aber eigene Werte. __init__ läuft beim Erzeugen. self steht für «genau dieses Objekt» und wird beim Aufruf nicht mitgegeben.

::: Fehler finden
? Jemand schreibt in melken: liter += menge ohne self. Was passiert?
liter ist dann eine lokale Variable.
Sie hat noch keinen Wert.
= UnboundLocalError. Ohne self gibt es kein Attribut.
:::

## Klassendiagramm
| Kuh |
| name: str, liter: float |
| melken(menge), beschreibe() |

Finde Klassen, indem du in der Beschreibung **Hauptwörter** markierst, und Methoden bei den **Verben**. Nicht jedes Hauptwort wird eine Klasse: «Name» ist ein Attribut.

## Vererbung
```py
class Fahrzeug:
    def __init__(self, tempo):
        self.tempo = tempo
    def info(self):
        return f"{self.tempo} km/h"

class Zahnradbahn(Fahrzeug):
    def __init__(self, tempo, steigung):
        super().__init__(tempo)
        self.steigung = steigung
    def info(self):
        return super().info() + f", {self.steigung} Prozent"

for f in [Fahrzeug(80), Zahnradbahn(9, 48)]:
    print(f.info())
---
80 km/h
9 km/h, 48 Prozent
```
Dieselbe Schleife, verschiedenes Verhalten: **Polymorphie**.

Teste jede Vererbung mit dem Satz «ist ein». Eine Zahnradbahn ist ein Fahrzeug: gut. Ein Zug ist ein Wagen? Nein, ein Zug **hat** Wagen. Dann gehört eine Liste von Wagen als Attribut hinein.

## Kapselung
Ein Bankkonto soll nie direkt über konto.saldo = 1000000 verändert werden. Der Zugriff geht über einzahlen() und abheben(), und dort prüft man. In Python zeigt ein Unterstrich an: Finger weg.

```py
class Konto:
    def __init__(self):
        self._saldo = 0
    def einzahlen(self, fr):
        if fr <= 0:
            raise ValueError("Betrag muss positiv sein")
        self._saldo += fr
    def saldo(self):
        return self._saldo
k = Konto()
k.einzahlen(250)
print(k.saldo())
---
250
```

## Von Pascal zu Oberon
Niklaus Wirth, der 1984 als bisher einziger Schweizer den **Turing-Preis** erhielt, entwarf nach Pascal die Sprachen Modula-2 und Oberon. Sein Grundsatz: so einfach wie möglich, aber nicht einfacher. Vergleiche Oberon-Typerweiterung mit Python-Vererbung und beurteile, was für ein Team mit zwanzig Personen übersichtlicher wäre.

## Modellierungsauftrag
Modelliert die Reservation einer SAC-Hütte: Hütte, Zimmer, Gast, Buchung. Zeichnet Attribute, Methoden und Beziehungen mit Kardinalitäten. Entscheidet, wo die Regel «nie mehr Buchungen als Betten» geprüft wird. Implementiert die Klasse Zimmer und schreibt fünf Tests, bevor ihr die Methode programmiert. Tauscht die Diagramme aus: Kann eine andere Gruppe sie **ohne Rückfrage** umsetzen?
