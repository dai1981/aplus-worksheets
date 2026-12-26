## Ein Spiel in fünf Blöcken

Eine Katze fängt Mäuse. Für jede Maus gibt es Punkte, und ab einer bestimmten Zahl hat sie gewonnen. Mehr als eine Variable, eine Schleife und eine Verzweigung brauchst du dafür nicht.

```blocks
wenn Flagge angeklickt
setze Punkte auf 0
wiederhole 5-mal
  ändere Punkte um 2
falls Punkte > 8, dann
  sage "Gewonnen!"
sonst
  sage "Noch einmal!"
| Fünf Mäuse zu je zwei Punkten: Am Ende steht der Zähler auf 10.
```

Die Farben sind kein Schmuck. In Blocksprachen wie Scratch gehören orange Blöcke zu Variablen, gelbe zur Steuerung und blaue zur Bewegung. So siehst du auf einen Blick, was ein Programm tut.

## „Setze“ und „ändere“ sind nicht dasselbe

**Setze** wirft den alten Wert weg und schreibt einen neuen hin. **Ändere um** nimmt den alten Wert und rechnet damit weiter. Denk an ein Sparschwein: Setzen heißt, es auszuleeren und neu zu füllen. Ändern heißt, etwas hineinzuwerfen oder mit einer negativen Zahl herauszunehmen.

| Block | Punkte danach |
| setze Punkte auf 7 | 7 |
| ändere Punkte um 3 | 10 |
| ändere Punkte um −4 | 6 |
| setze Punkte auf 1 | 1 |

## Die Zettelmethode

Schreib für jede Variable eine Spalte auf ein Blatt. Nach jedem Block notierst du den neuen Wert. Das dauert eine Minute und rettet dich vor fast jedem Rechenfehler.

::: Schleife mit einer Bedingung darin
? setze x auf 1. wiederhole 4-mal: falls x < 5, dann ändere x um 2, sonst ändere x um 1. Welchen Wert hat x am Ende?
1. Durchgang: 1 ist kleiner als 5, x wird 3.
2. Durchgang: 3 ist kleiner als 5, x wird 5.
3. Durchgang: 5 ist nicht kleiner als 5, x wird 6.
4. Durchgang: x wird 7.
= 7
:::

Achte auf den dritten Durchgang. „Kleiner als 5“ gilt für die 5 selbst nicht mehr. An solchen **Grenzwerten** entstehen die meisten Bugs.

## Welche Schleife passt?

- Du kennst die Anzahl vorher: „wiederhole 12-mal“. Beispiel: zwölf Strahlen einer Sonne zeichnen.
- Du kennst nur das Ziel: „wiederhole bis …“. Beispiel: laufen, bis der Rand berührt wird.
- Es soll nie aufhören: „wiederhole fortlaufend“. Beispiel: ständig prüfen, ob eine Taste gedrückt ist.

Bei der zweiten Art muss im Innern etwas passieren, das das Ziel näher bringt. Sonst dreht sich das Programm für immer im Kreis.

## Was alle einmal falsch machen

- Der „setze Punkte auf 0“-Block steckt **in** der Schleife. Dann beginnt der Zähler bei jedem Durchgang neu. <!--wrong-->
- Zwei „falls“ hintereinander statt „falls … sonst“. Dann können beide Teile laufen, wenn der erste den Wert verändert. <!--wrong-->
- „falls Punkte = 10“, obwohl der Zähler in Dreierschritten springt. Er geht von 9 auf 12, die 10 kommt nie vor. „größer als 9“ ist sicherer. <!--wrong-->

## Bau es um

1. Ändere das Mäusespiel so, dass jede dritte Maus einen Extrapunkt bringt.
2. Lass die Katze drei Leben haben. Welche Variable brauchst du?
3. Ersetze „wiederhole 5-mal“ durch „wiederhole bis Punkte > 20“. Wie viele Mäuse sind das? Nach 10 Mäusen steht der Zähler auf 20, das ist noch nicht größer. Es sind also 11.
