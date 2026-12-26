## Eine Variable für die ganze Mannschaft

Elf Spielernamen in elf Variablen? Dann müsste jede Auswertung elf Zeilen haben. Eine Liste fasst alles unter einem Namen zusammen, und der Platz in der Liste ist die Rückennummer.

```py
team = ["Ada", "Ben", "Cem", "Dora"]
print(team[0])
print(team[-1])
print(len(team))
---
Ada
Dora
4
```

## Warum bei null anfangen?

Der Index sagt nicht „der wievielte“, sondern „wie weit vom Anfang entfernt“. Ada steht direkt am Anfang, also Abstand 0. Dora ist drei Schritte entfernt, also Index 3. Daraus folgt: Bei n Elementen ist der letzte Index immer n − 1. Fragst du nach `team[4]`, gibt es einen **IndexError**.

Negative Zahlen laufen von hinten. `-1` ist das letzte Element, `-2` das vorletzte. Das ist praktisch, wenn du die Länge nicht kennst.

## Ausschneiden mit dem Doppelpunkt

!cells W_: I N F O R M A T I K | Unter jedem Buchstaben steht sein Index.

`wort[2:5]` liefert die Zeichen mit den Indizes 2, 3 und 4, also FOR. Die Schere setzt **vor** dem jeweiligen Index an. Deshalb ist die Länge des Stücks einfach Ende minus Anfang.

::: Schere ansetzen
? wort = "INFORMATIK". Was liefern wort[:4] und wort[6:]?
Ohne Startwert geht es ganz vorne los: Indizes 0 bis 3.
Ohne Endwert geht es bis zum Schluss: Indizes 6 bis 9.
= INFO und ATIK
:::

## Listen wachsen und schrumpfen

```py
einkauf = ["Milch", "Brot"]
einkauf.append("Eier")
einkauf.insert(0, "Obst")
einkauf.remove("Brot")
print(einkauf)
---
['Obst', 'Milch', 'Eier']
```

- `append` hängt hinten an.
- `insert` drängelt sich an einem Platz dazwischen.
- `remove` löscht den ersten Treffer nach seinem **Wert**.
- `pop` nimmt das letzte Element heraus und gibt es zurück.

## Listen darf man ändern, Zeichenketten nicht

`team[1] = "Bea"` tauscht einen Namen aus. Bei einem Text klappt das nicht: `wort[0] = "X"` führt zu einem TypeError. Methoden wie `upper()` liefern stattdessen einen **neuen** Text. Du musst ihn auffangen:

```py
name = "lea"
name.upper()
print(name)
name = name.upper()
print(name)
---
lea
LEA
```

## Drei Muster, die immer wiederkehren

**Zählen, Summieren, Größtes suchen.** Alle drei gehen einmal durch die Liste und merken sich etwas in einer Variablen.

```py
zeiten = [14.2, 13.8, 15.1, 13.5]
beste = zeiten[0]
for z in zeiten:
    if z < beste:
        beste = z
print(beste)
---
13.5
```

Als Startwert nimmt man das erste Element und nicht 0. Sonst wäre 0 am Ende die angeblich beste Zeit.

## Fallen beim Verändern

- In einer Schleife Elemente aus genau der Liste löschen, durch die man gerade läuft. Dabei werden welche übersprungen. Leg lieber eine neue Liste an. <!--wrong-->
- `liste = liste.append(5)` schreiben. append gibt None zurück, und die Liste ist verloren. <!--wrong-->
- `b = a` für eine Kopie halten. Beide Namen zeigen auf dieselbe Liste. Eine Kopie liefert `a[:]`. <!--wrong-->

## Zum Tüfteln

1. Drehe ein Wort um. Probiere `wort[::-1]`.
2. Zähle, wie oft „e“ in einem Satz steht, erst mit einer Schleife, dann mit `count`.
3. Prüfe, ob ein Wort von vorn und hinten gleich ist, zum Beispiel „reittier“ oder „lagerregal“.
