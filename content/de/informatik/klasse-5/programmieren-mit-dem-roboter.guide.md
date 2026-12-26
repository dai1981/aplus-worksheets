## Werde selbst zum Roboter

Leg mit Klebeband ein Gitter auf den Boden oder nutze die Fliesen im Bad. Stell dich auf ein Feld und lass dir Befehle geben. „Gehe 2 vor“: zwei Fliesen in Blickrichtung. „Drehe rechts“: Du drehst dich auf der Stelle, deine Füße verlassen das Feld nicht. Schon nach drei Befehlen spürst du, warum so viele Aufgaben an derselben Stelle schiefgehen: Nach einer Drehung ist „vor“ plötzlich eine andere Richtung.

## Zwei Dinge merken: Feld und Nase

Notiere nach jedem Befehl zwei Angaben, das **Feld** (Spalte, Zeile) und die **Blickrichtung** als Pfeil.

| Befehl | Feld | Blick |
| Start | (1, 3) | → |
| gehe 2 vor | (3, 3) | → |
| drehe links | (3, 3) | ↑ |
| gehe 1 vor | (3, 2) | ↑ |

In der dritten Zeile ändert sich nur der Pfeil, in den anderen nur das Feld. Beides zugleich passiert nie.

!robot 5 4 1,3,R F2 TL F1 | Der Weg zur Tabelle: Start in Spalte 1, Zeile 3, Blick nach rechts.

## Links ist nicht immer links auf dem Blatt

Schaut der Roboter zu dir, also nach unten, liegt sein rechter Arm auf deiner linken Seite. Zwei Tricks helfen:

- Dreh das Blatt so, dass der Roboter von dir wegschaut. Dann stimmt sein Rechts mit deinem überein.
- Merke dir die Kette ↑ → ↓ ←. „Drehe rechts“ geht einen Pfeil weiter, „drehe links“ einen zurück.

::: Drei halbe Rätsel in einem
? Der Roboter schaut nach oben. Er führt aus: drehe rechts, drehe rechts, drehe links. Wohin schaut er?
Kette: von ↑ nach →, dann nach ↓.
Drehe links geht einen Pfeil zurück: von ↓ nach →.
= nach rechts
:::

## Schleifen zählen, ohne sich zu verlaufen

Was eingerückt unter „wiederhole“ steht, gehört zur Schleife. Alles andere läuft nur einmal.

```blocks
wiederhole 4-mal
  gehe 2 vor
  drehe rechts
gehe 1 vor
| Die letzte Zeile ist nicht eingerückt.
```

Der Roboter läuft hier 4 · 2 = 8 Felder in der Schleife und danach noch 1 Feld, zusammen 9. Die vier Drehungen kosten kein Feld. Weil vier Rechtsdrehungen eine volle Drehung ergeben, steht er nach der Schleife wieder am Start und schaut wie zu Beginn. Er ist ein Quadrat gelaufen.

## Einen Bug jagen

Kommt der Roboter falsch an, rate nicht wild herum. Geh so vor:

1. Spiel das Programm langsam mit dem Finger nach.
2. Halte an, sobald der Finger zum ersten Mal vom gewünschten Weg abweicht.
3. Der Befehl davor ist verdächtig. Ändere **nur ihn** und starte neu.

Oft ist es eine falsche Drehrichtung oder eine Zahl, die um eins zu groß ist.

## Diese Sätze stimmen nicht

- „Drehe rechts heißt: geh ein Feld nach rechts.“ Der Roboter bleibt stehen und schaut nur anders. <!--wrong-->
- „wiederhole 3-mal: gehe 2 vor sind fünf Felder.“ Man muss malnehmen: Es sind 6. <!--wrong-->
- „Ein kürzeres Programm ist immer richtiger.“ Richtig ist, was am Ziel ankommt. Kürzer ist nur bequemer. <!--wrong-->

## Knobelei

- Mit welchem Schleifenprogramm läuft der Roboter ein Rechteck mit den Seiten 3 und 1? Eine Lösung: wiederhole 2-mal: gehe 3 vor, drehe rechts, gehe 1 vor, drehe rechts.
- Wie dreht man nach links, wenn der Befehl „drehe links“ kaputt ist? Dreimal rechts drehen.
- In Schulen wird oft mit Scratch, dem Calliope mini oder Lernrobotern gearbeitet. Die Befehle heißen dort etwas anders, das Denken bleibt gleich.
