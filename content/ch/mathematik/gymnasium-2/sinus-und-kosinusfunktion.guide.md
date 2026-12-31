## Der Kreis wird abgewickelt
Trag den Winkel nach rechts ab und die Höhe des Punktes nach oben. Aus der Drehung wird eine Welle.
!fn 0 6.28 -1.5 1.5 1.57 0.5 sin(x) ~cos(x) | sin x und (gestrichelt) cos x. Ein Kästchen ist {π/2}.

cos ist die Sinuskurve, um {π//2} nach links verschoben.

## Vier Regler
f(x) = a · sin(b · (x − c)) + d

| Regler | bewirkt |
| a | Höhe der Ausschläge |
| b | Anzahl Wellen auf 2π |
| c | Verschiebung nach rechts |
| d | Mittellinie |

Bei sin(2x − π) ist die Verschiebung **nicht** π. Klammere zuerst 2 aus: sin(2 · (x − {π//2})). Verschoben wird um {π//2}.

::: Tageslänge in Zürich
? Der längste Tag dauert rund 16 h, der kürzeste rund 8.4 h. Stell eine Funktion auf (t in Tagen nach dem 21. März).
d = (16 + 8.4) : 2 = 12.2
a = (16 − 8.4) : 2 = 3.8
b = 2π : 365
= f(t) = 12.2 + 3.8 · sin({2π//365} · t)
:::

Am 20. Mai (t = 60) liefert das 12.2 + 3.8 · sin 1.033 ≈ 15.5 h. Schau in einem Kalender nach, wie gut das passt. Im Tessin sind die Unterschiede etwas kleiner, weil es südlicher liegt.

## Aus einem Graphen lesen
Bestimme zuerst Maximum und Minimum. Mittelwert: d. Halber Abstand: a. Abstand von einem Maximum zum nächsten: Periode p, dann b = {2π//p}. Zum Schluss die Verschiebung an einem Punkt, wo die Kurve die Mittellinie **steigend** kreuzt.

## Töne sind Sinuswellen
Der Kammerton a¹ schwingt 440-mal pro Sekunde: sin(2π · 440 · t). Doppelte Frequenz ist eine Oktave höher. Ein Alphorn erzeugt nur Töne mit 1-, 2-, 3-, 4-fachem … der Grundfrequenz. Darunter ist der elfte, das «Alphorn-Fa», das für unsere Ohren schräg zwischen fis und f liegt.

Mischst du sin(440…) und sin(442…), wird es zweimal pro Sekunde laut und leise. Diese Schwebung hören Musikerinnen beim Stimmen.

## Wechselstrom
Aus der Steckdose kommen 230 V mit 50 Hz. 230 ist der **Effektivwert**. Die Kurve erreicht 230 · √2 ≈ 325 V. Also u(t) = 325 · sin(100π · t). Wie lange dauert eine Periode? {1/50} s, das sind 20 ms.

## Klang sehen
Installiere eine Oszilloskop-App und pfeife. Du siehst fast eine reine Sinuskurve. Sing danach ein «a» und ein «i» auf derselben Höhe. Die Periode bleibt gleich, die Form ändert sich. Das ist die Klangfarbe.
