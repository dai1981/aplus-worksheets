## Keksausstecher
Die Klasse ist der Ausstecher, die Objekte sind die Kekse. Alle haben dieselbe Form, aber jeder ist anders verziert.

```py
class Konto:
    def __init__(self, name, stand=0):
        self.name = name
        self._stand = stand
    def einzahlen(self, betrag):
        if betrag > 0:
            self._stand += betrag
    def abheben(self, betrag):
        if betrag <= self._stand:
            self._stand -= betrag
            return True
        return False
    def stand(self):
        return self._stand
a = Konto("Selma", 50)
b = Konto("Jakob")
a.einzahlen(30)
print(a.stand(), b.stand(), b.abheben(10))
---
80 0 False
```
| Begriff | im Programm |
| Klasse | Konto |
| Objekt | a und b |
| Attribut | name, _stand |
| Methode | einzahlen() |
| Konstruktor | __init__ |

**self** heißt „ich selbst“. Vergisst du es, wirfst du die Daten nach der Methode weg.

## Kapselung
Würde jeder direkt a._stand = 1000000 schreiben, wäre die Bank pleite. Deshalb führt der Weg nur über Methoden, die **prüfen**. Der Unterstrich ist in Python eine Bitte, in Java sorgt private wirklich dafür.

## Vererbung: „ist ein“
```py
class Tier:
    def __init__(self, name):
        self.name = name
    def laut(self):
        return "..."
class Kuh(Tier):
    def laut(self):
        return "Muh"
class Murmeltier(Tier):
    def laut(self):
        return "Pfiff"
for t in (Kuh("Liesl"), Murmeltier("Max")):
    print(t.name, t.laut())
---
Liesl Muh
Max Pfiff
```
Derselbe Aufruf, verschiedenes Verhalten: **Polymorphie**.

::: „ist ein“ oder „hat ein“?
? Auto – Motor, Dackel – Hund, Klasse – Schüler, Quadrat – Viereck
Sprich beide Sätze laut.
= hat, ist, hat, ist. Nur „ist ein“ wird Vererbung.
:::

## Vom Text zum Diagramm
„Die Bücherei verleiht Bücher an Mitglieder. Ein Mitglied darf fünf Bücher haben.“ Hauptwörter werden Klassen oder Attribute, Zeitwörter werden **Methoden**. Aus „fünf“ wird eine Prüfung.

## Wann lieber nicht?
Für ein Programm mit 15 Zeilen reichen Funktionen. Klassen helfen, wenn viele gleichartige Dinge eigene Zustände haben.

## Modelliere
Entwirf Klassen für eine Schihütte mit Tischen, Bestellungen und Speisen. Zeichne für jede Klasse einen Kasten mit drei Fächern. Tausche und such in der fremden Lösung **eine** Methode, die in der falschen Klasse steht.
