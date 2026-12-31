## Schau mit den Augen des Roboters
Links ist nicht dein Links, sondern **seines**. Schaut er zu dir, ist es umgekehrt. Trick: Dreh das Blatt, bis er nach oben schaut. Oder steh auf und laufe mit.

!robot 6 4 1,4,U F3 TR F2 TR F1 | Start unten links: drei hoch, zwei nach rechts, eins hinunter.

::: Wo steht er?
? Der Roboter startet in Spalte 1, Zeile 4 und schaut nach oben. Er geht 3 vor, dreht rechts, geht 2 vor, dreht rechts, geht 1 vor.
3 hoch: Zeile 1
2 nach rechts: Spalte 3
1 hinunter: Zeile 2
= Spalte 3, Zeile 2, Blick nach unten
:::

## Schleifen sparen Tipparbeit
```blocks
wiederhole 3-mal
  gehe 2 vor
  drehe rechts
  gehe 1 vor
  drehe links
| Das gibt eine Treppe mit drei Stufen.
```
Ohne Schleife wären es zwölf Zeilen. Eingerückt heisst: gehört zur Schleife. Steht ein Befehl vorne am Rand, kommt er erst **danach** dran, und zwar nur einmal.

## Thymio und die Schildkröte
Den kleinen weissen Roboter **Thymio** haben Forschende in Lausanne und Zürich entwickelt. Er steht in vielen Schweizer Schulen. Mit Sensoren spürt er Hindernisse und die Tischkante. Auch mit einer gezeichneten Schildkröte lernen hier viele Kinder: In Logo zeichnet sie mit Befehlen Quadrate und Blumen. Für ein Quadrat dreht sie 4-mal um 90 Grad. Und für ein Sechseck? 360 : 6 = 60, also 6-mal um 60 Grad.

## Drei häufige Pannen
| Panne | Folge |
| links statt rechts | gespiegelter Weg |
| einmal zu oft gedreht | alles danach ist falsch |
| Zeile nicht eingerückt | läuft nur einmal |

Fehler heissen in der Informatik **Bugs**. Suche sie so: Führe Zeile für Zeile aus und schreib nach jeder die Position auf. Dort, wo dein Zettel und der Roboter nicht mehr übereinstimmen, sitzt der Fehler.

## Schweizerkreuz-Auftrag
Zeichne auf Häuschenpapier ein Kreuz aus fünf gleich grossen Quadraten. Fahre den Rand ab. Schreib die Befehle auf und finde das Muster: 1 vor, rechts, 1 vor, links … Wie oft wiederholt es sich? Am Schluss musst du wieder am Start stehen und gleich schauen wie am Anfang. Es geht mit einer Schleife, die **viermal** läuft.
