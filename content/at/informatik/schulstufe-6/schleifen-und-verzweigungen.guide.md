## Der Skilift als Programm
```blocks
wenn Karte gelesen
falls Punkte größer als 0, dann
  ändere Punkte um -1
  sage "Drehkreuz offen"
sonst
  sage "Bitte zur Kassa"
| Genau einer der beiden Teile läuft.
```
Die Bedingung ist entweder wahr oder falsch, „vielleicht“ gibt es nicht. „Wie viele Punkte?“ ist **keine** Bedingung.

## Variable: eine Schachtel mit Schild
```blocks
setze Punkte auf 5
wiederhole 3-mal
  ändere Punkte um 4
sage Punkte
| Nach jeder Runde: 9, 13, 17.
```
„Setze“ wirft den alten Wert weg, „ändere“ rechnet dazu. Steht „setze“ **in** der Schleife, fängst du jedes Mal von vorn an. Das ist der häufigste Fehler.

::: Mitschreiben
? setze x auf 20. wiederhole 4-mal: ändere x um −3. Danach: ändere x um 1.
20, 17, 14, 11, 8
8 + 1 = 9
= 9
:::

## Schleife in der Schleife
```blocks
wiederhole 3-mal
  wiederhole 5-mal
    klatsche
  stampfe
| 15-mal klatschen, 3-mal stampfen
```
Innen läuft **alles** fertig, bevor außen weitergezählt wird. Denk an Minuten und Stunden.

## Welche Schleife passt?
| Situation | Schleife |
| 10 Liegestütze | wiederhole 10-mal |
| rühren, bis es dick ist | wiederhole bis |
| Ampel | wiederhole fortlaufend |

## Zwei Fragen auf einmal
Hochschaubahn: falls Größe über 1,20 m **und** Alter über 6. Beides muss stimmen. Gratis-Eintritt: falls unter 6 **oder** Geburtstag heute. Eines reicht.

::: Eintritt
? Mira ist 1,25 m und 6 Jahre alt. Darf sie fahren?
1,25 ist über 1,20: wahr
6 ist über 6: falsch
= Nein. „Über 6“ heißt ab 7.
:::
Solche **Grenzwerte** gehören immer getestet: 5, 6 und 7.

## Debuggen wie ein Profi
Bau in Scratch überall „sage x“ ein. Dann siehst du, wann der Wert zum ersten Mal falsch ist. Danach die Hilfen wieder löschen.

## Zauberquadrat
Zeichne mit dem Malstift: wiederhole 4-mal gehe 100, drehe 90 Grad. Ändere nur zwei Zahlen und mach daraus ein Dreieck, ein Sechseck und einen Stern. Welche **Regel** verbindet Anzahl und Winkel?
