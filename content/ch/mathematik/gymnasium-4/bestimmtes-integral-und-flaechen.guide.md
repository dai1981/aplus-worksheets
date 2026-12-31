## Viele schmale Streifen
Zerleg die Fläche unter einer Kurve in dünne Rechtecke und addiere. Je schmaler, desto genauer. Das Zeichen ∫ ist ein langes S für **Summe**, dx die winzige Breite.

Für f(x) = x² auf [0; 1] mit vier Streifen: Untersumme 0.21875, Obersumme 0.46875. Mit hundert: 0.32835 und 0.33835. Dazwischen liegt {1/3}.

## Warum hilft die Stammfunktion?
Sei A(x) die Fläche von a bis x. Rückst du ein Stückchen h weiter, kommt ungefähr ein Rechteck f(x) · h dazu. Also ist die Änderungsrate von A gleich f(x). A ist eine Stammfunktion! Das ist der **Hauptsatz**: Zwei scheinbar fremde Probleme, Tangente und Fläche, sind Umkehrungen voneinander.
!fn -1 5 -4 4 1 1 x^2-4*x+3 A,1,0 B,3,0 | Zwischen 1 und 3 liegt die Fläche unter der Achse.

::: Fläche oder Integral?
? f(x) = x² − 4x + 3 auf [0; 3]. Bestimme beides.
F(x) = {1/3}x³ − 2x² + 3x
F(0) = 0, F(1) = {4/3}, F(3) = 0
Integral: 0 − 0 = 0
Fläche: {4/3} + {4/3}
= Integral 0, Fläche {8/3}
:::

Das Integral **verrechnet**, die Fläche zählt alles positiv. Darum immer zuerst die Nullstellen suchen.

| Frage | rechne |
| Bilanz (Zufluss minus Abfluss) | Integral |
| Fläche in cm² | Beträge der Teile |
| zwischen zwei Kurven | obere minus untere |

## Zwischen zwei Kurven
Schnittpunkte finden, Differenz bilden, integrieren. Es ist egal, ob die Kurven unter der x-Achse liegen, denn beim Abziehen fällt die Achse heraus. Zwischen y = x und y = x² von 0 bis 1: {1/2} − {1/3} = {1/6}.

## Speichersee
Fliessen Q(t) m³/s in einen Stausee, ist das Integral die Wassermenge. Im Winter leeren sich die Seen, im Frühsommer füllen sie sich mit Schmelzwasser. Die Schweizer Speicherseen fassen zusammen knapp 9 TWh Energie. Auf der Website des Bundesamts für Energie findest du den aktuellen Füllstand als Kurve. Wo ist ihr Integrand null? Am Hoch- und am Tiefpunkt.

## Mittelwert
Mittlere Höhe von f auf [a; b]: Integral durch (b − a). Stell dir vor, die Fläche unter der Kurve wäre Wasser. Entfernst du die Wellen, steht es genau so hoch. Für x² auf [0; 3] ist es 9 : 3 = 3.

## Volumen durch Drehen
Lass den Graphen von √x um die x-Achse rotieren. Jede Scheibe ist ein Kreis mit Fläche π · x. Von 0 bis 4: π · 8 ≈ 25.1. So berechnet man Vasen, Gläser und Glocken. Miss die Radien deines Lieblingsglases alle 1 cm und summiere die Scheiben. Stimmt der Messbecher zu?
