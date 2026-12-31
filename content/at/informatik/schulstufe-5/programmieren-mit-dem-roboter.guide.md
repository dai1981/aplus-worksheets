## Mit dem Finger mitgehen
!robot 6 4 1,4,U F2 TR F3 TL F1 | Zwei hinauf, nach rechts drehen, drei vor, nach links drehen, eins hinauf

Leg einen Radiergummi mit Spitze auf das Gitter. Er ist der Roboter. Drehen heißt **am Platz** drehen. Nur „gehe vor“ ändert das Feld.

::: Wo steht er?
? Der Roboter schaut nach oben: gehe 3 vor, drehe rechts, gehe 2 vor, drehe rechts, gehe 1 vor.
hinauf 3, nach rechts 2, hinunter 1
= 2 Felder höher und 2 Felder weiter rechts. Er schaut nach unten.
:::

## Rechts vom Roboter aus
Schaut der Roboter zu dir herunter, ist **sein** Rechts dein Links. Steh auf und dreh dich mit, dann passiert dir das nicht.

| schaut nach | drehe rechts | drehe links |
| oben | rechts | links |
| rechts | unten | oben |
| unten | links | rechts |
| links | oben | unten |

## Weniger schreiben mit Schleifen
```blocks
wiederhole 4-mal
  gehe 3 vor
  drehe rechts
| Der Weg ist ein Quadrat, am Ende steht er wieder am Start.
```
Ohne Schleife wären das acht Zeilen. Nur was **eingerückt** ist, wird wiederholt.

::: Wie viele Felder?
? wiederhole 5-mal: gehe 2 vor, drehe links. Danach: gehe 4 vor.
5 · 2 = 10
10 + 4 = 14
= 14 Felder. Die 4 zählen nur einmal.
:::

## Bugs suchen
Der Roboter landet falsch? Rate nicht. Spiel das Programm Zeile für Zeile durch und halt an, sobald er **zum ersten Mal** vom Plan abweicht. Dort sitzt der Fehler, nicht am Ende.
!robot 5 4 1,4,U F1 TR F3 goal=4,2 | Ziel verfehlt. Er ging nur eins hinauf statt zwei.

## Wo solche Roboter arbeiten
In großen Lagern, etwa beim Onlinehandel in Niederösterreich, fahren flache Wagen auf einem Gitter aus Markierungen am Boden. Auch der Mähroboter im Nachbargarten kennt nur: fahren, drehen, Hindernis?

## Lebender Roboter
Klebt mit Malerband ein Gitter in den Gang. Ein Kind gibt nur die drei Befehle, ein anderes geht mit **verbundenen Augen**. Kommt ihr zur Tür? Schreibt das Programm danach mit möglichst wenigen Zeilen auf.
