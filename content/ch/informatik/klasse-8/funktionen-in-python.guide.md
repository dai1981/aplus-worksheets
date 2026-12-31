## Einmal schreiben, oft benutzen
```py
def franken(euro, kurs=0.95):
    return round(euro * kurs, 2)

print(franken(20))
print(franken(20, 1.02))
---
19.0
20.4
```
In Zeile 1 stehen die **Parameter**, beim Aufruf die Argumente. kurs hat einen Standardwert und darf fehlen.

## return ist nicht print
| return | print |
| gibt den Wert zurück | zeigt ihn nur an |
| man kann weiterrechnen | danach ist er weg |
| beendet die Funktion | es geht weiter |

```py
def zeige(x):
    print(x * 2)

a = zeige(4)
print(a)
---
8
None
```
Wer return vergisst, bekommt **None**. Das ist der häufigste Fehler in diesem Kapitel.

::: Was wird ausgegeben?
? def f(x): return x + 1 und def g(x): return f(x) * f(x). Was ist g(3)?
f(3) = 4
4 × 4 = 16
= 16
:::

Rechne von innen nach aussen, wie bei Klammern.

## Was drinnen passiert, bleibt drinnen
```py
total = 100
def rabatt(betrag):
    total = betrag * 0.9
    return total
print(rabatt(50), total)
---
45.0 100
```
Das total in der Funktion ist eine **andere** Schachtel. Sie verschwindet am Ende des Aufrufs.

## Grosse Aufgabe zerlegen
Für ein Programm «Wanderzeit» braucht es Teile. Die Schweizer Wanderwege rechnen vereinfacht mit rund 4.2 km pro Stunde in der Ebene und dazu Zeit für Höhenmeter.
```py
def grundzeit(km):
    return km / 4.2 * 60

def aufstieg(hm):
    return hm / 400 * 60

def wanderzeit(km, hm):
    laenger = max(grundzeit(km), aufstieg(hm))
    kuerzer = min(grundzeit(km), aufstieg(hm))
    return round(laenger + kuerzer / 2)

print(wanderzeit(8.4, 600), "min")
---
165 min
```
Jede Funktion kann man einzeln testen. Vergleicht euer Ergebnis mit einem gelben Wegweiser und passt die Formel an.

## Gute Funktionen
Ein Name mit Verb, höchstens etwa zehn Zeilen, **eine** Aufgabe. Liest man nur die Namen, versteht man das Programm schon.

## Teste, bevor du abgibst
Schreib eine Funktion ist_plz(text), die prüft, ob ein Text eine Schweizer Postleitzahl sein kann: vier Ziffern, die erste nicht 0. Überlegt euch **vor** dem Programmieren acht Testfälle: "8001", "0999", "80", "80012", "80a1", "", " 8001", "9658". Welche sollen True ergeben? Tauscht die Tests mit einer anderen Gruppe. Wessen Funktion besteht fremde Tests?
