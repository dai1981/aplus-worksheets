## Wagen eines Zuges
!cells Gepäck Bistro* Familie Ruhe Velo | Der erste Wagen hat die Nummer 0.

```py
zug = ["Gepäck", "Bistro", "Familie", "Ruhe", "Velo"]
print(zug[1], zug[-1], len(zug))
print(zug[1:4])
zug.append("Schlaf")
zug.remove("Bistro")
print(zug)
---
Bistro Velo 5
['Bistro', 'Familie', 'Ruhe']
['Gepäck', 'Familie', 'Ruhe', 'Velo', 'Schlaf']
```
Fünf Wagen, aber der letzte Index ist **4**. zug[5] gibt am Anfang einen IndexError. Bei [1:4] ist die 4 nicht mehr dabei, genau wie bei range.

::: Index raten
? pegel = [3, 8, 5, 8, 2]. Was sind pegel[2], pegel[-2] und pegel[:2]?
Index 2: der dritte Wert, 5
von hinten der zweite: 8
die ersten beiden: 3 und 8
= 5, 8 und [3, 8]
:::

## Eine Liste durchgehen
```py
pegel = [434, 436, 441, 439]
hoch = pegel[0]
for p in pegel:
    if p > hoch:
        hoch = p
print(hoch, sum(pegel) / len(pegel))
---
441 437.5
```
Beginne beim Suchen des grössten Werts mit dem **ersten Element**, nicht mit 0. Bei lauter Wintertemperaturen unter null käme sonst 0 heraus, und die gab es gar nie.

## Text ist auch eine Reihe
```py
ort = "Winterthur"
print(ort[0], ort[-4:], ort.upper())
print(ort.count("t"), "thur" in ort)
print("Bern;Olten;Aarau".split(";"))
---
W thur WINTERTHUR
2 True
['Bern', 'Olten', 'Aarau']
```
Listen kann man ändern, Texte **nicht**. ort[0] = "w" gibt einen Fehler. Man baut stattdessen einen neuen Text.

## Zwei Namen, eine Liste
```py
a = [1, 2]
b = a
c = a.copy()
b.append(3)
print(a, c)
---
[1, 2, 3] [1, 2]
```
b = a macht keine Kopie. Beide Namen zeigen auf dieselbe Liste, wie zwei Wegweiser auf dieselbe Hütte.

## AHV-Nummer prüfen
Jede Schweizer AHV-Nummer beginnt mit 756 und hat am Schluss eine Prüfziffer. Die ersten zwölf Ziffern werden abwechselnd mit 1 und 3 multipliziert. Die letzte Ziffer ergänzt auf den nächsten Zehner.
```py
nr = "756123456789"
s = 0
for i in range(12):
    s = s + int(nr[i]) * (3 if i % 2 else 1)
print((10 - s % 10) % 10)
---
7
```
Dieselbe Regel gilt für den Strichcode auf Lebensmitteln. Tippt die Ziffern einer Packung ein. Welche Tippfehler erkennt das Verfahren: eine falsche Ziffer, zwei vertauschte Nachbarn? Findet ein Paar, dessen Tausch **nicht** auffällt.
