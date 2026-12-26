## Das Beste herausholen
Möglichst viel Fläche, möglichst wenig Blech, möglichst kurzer Weg: Sobald eine Größe extrem werden soll und von **einer** Variablen abhängt, hilft die Ableitung. Die Kunst liegt davor, im Aufstellen.

## Vier Stationen
1. **Skizze** mit Variablen
2. **Zielfunktion:** Was soll extrem werden? Zunächst dürfen zwei Variablen vorkommen.
3. **Nebenbedingung:** Was ist fest? Damit eine Variable ersetzen.
4. Definitionsbereich, ableiten, Kandidat prüfen, Ränder prüfen, Antwort

Verwechsle Ziel und Bedingung nicht. „240 cm² Material, größtes Volumen“: Volumen ist das Ziel, Material die Bedingung.

::: Gehege an der Mauer
? 40 m Zaun für ein rechteckiges Gehege, eine Seite ist die Hauswand.
Nebenbedingung: 2x + y = 40, also y = 40 − 2x
A(x) = x(40 − 2x) = 40x − 2x²
A′(x) = 40 − 4x = 0, x = 10
A″ = −4, also Maximum, y = 20
= 10 m tief, 20 m breit, 200 m²
:::

Es ist **kein** Quadrat, sondern ein halbes. Mit dem Spiegelbild hinter der Mauer wäre es eines.

## Schachtel aus einem Blatt
Aus 30 cm × 30 cm werden an den Ecken Quadrate mit der Seite x ausgeschnitten. V(x) = x(30 − 2x)² für 0 < x < 15. V′(x) = (30 − 2x)(30 − 6x). Nullstellen 15 und 5. x = 15 ergibt gar keine Schachtel, also x = 5 und V = 2000 cm³.

| x in cm | V in cm³ |
| 3 | 1728 |
| 5 | 2000 |
| 7 | 1792 |

## Die günstigste Dose
Bei festem Volumen V = πr²h soll O = 2πr² + 2πrh klein werden. h = {V//πr²} eingesetzt: O(r) = 2πr² + {2V//r}. O′ = 0 führt auf r³ = {V//2π}, und das bedeutet h = 2r: **Höhe gleich Durchmesser**. Echte Dosen sind oft schlanker, weil Boden und Deckel dicker sind, weil man sie greifen will und weil sie im Regal größer wirken.

## Abstand zum Graphen
Welcher Punkt auf y = √x liegt dem Punkt (2 | 0) am nächsten? Minimiere das **Quadrat** des Abstands: d² = (x − 2)² + x = x² − 3x + 4. Ableitung 2x − 3 = 0, x = 1,5. Das Weglassen der Wurzel verändert die Stelle nicht und erspart viel Rechnerei.

## Wann der Rand gewinnt
Ein Draht von 1 m wird zerschnitten und zu Quadrat und Kreis gebogen. Die Ableitung liefert die Aufteilung mit der **kleinsten** Gesamtfläche. Die größte erreicht man am Rand: alles für den Kreis. Der Wert mit f′ = 0 ist also nicht automatisch die Antwort.

## Rettungsschwimmerin
Eine Person ruft 50 m vor dem Strand um Hilfe. Die Rettungsschwimmerin steht 100 m weiter seitlich am Wasser. Sie läuft 6 m/s und schwimmt 1,5 m/s. Wo soll sie ins Wasser gehen? Stellt die Zeitfunktion auf und findet das Minimum rechnerisch oder am Graphen. Vergleicht mit dem Bauchgefühl der Klasse. Licht macht es beim Übergang von Luft in Wasser übrigens ganz genauso.
