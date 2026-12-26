## Von Streifen zur Fläche
Wie groß ist die Fläche unter einer krummen Kurve? Zerschneide sie in schmale Rechtecke. Unter x² von 0 bis 1 liefern zehn Streifen 0,285 (zu klein) und 0,385 (zu groß), hundert Streifen schon 0,328 und 0,338. Beide rücken gegen {1/3}. Dieser gemeinsame Grenzwert ist das **Integral**. Das Zeichen ∫ ist ein langes S für „Summe“.

## Der Hauptsatz
Die Überraschung der Analysis: Man muss die Streifen gar nicht addieren. Es genügt eine Stammfunktion: obere Grenze einsetzen, untere einsetzen, subtrahieren.

::: Klammern retten Vorzeichen
? ∫ von −1 bis 2 über (3x² − 2x) dx
F(x) = x³ − x²
F(2) = 8 − 4 = 4
F(−1) = −1 − 1 = −2
4 − (−2) = 6
= 6
:::

Das C darfst du weglassen, es hebt sich beim Subtrahieren auf.

## Integral ist nicht gleich Fläche
Was unter der x-Achse liegt, zählt **negativ**. Für sin x von 0 bis 2π ist das Integral 0, die Fläche aber 4.

!fn 0 2*pi -1 1 pi/2 1 sin(x) | Über und unter der Achse liegt gleich viel. Das Integral hebt sich auf, die Fläche nicht.

| Gefragt ist | Vorgehen |
| Integral, Bilanz | einfach von a bis b |
| Flächeninhalt | an Nullstellen teilen, Beträge addieren |
| Fläche zwischen f und g | Schnittstellen suchen, obere minus untere |

Bei „zwischen zwei Kurven“ ist es egal, ob die x-Achse dazwischen verläuft. Es zählt nur der Unterschied.

## Bilanzen deuten
Ist f(t) der Zufluss in l/min, dann ist das Integral die **gesamte Änderung** in Litern. Aus Geschwindigkeit wird Weg, aus Leistung wird Energie. Einheit: y-Einheit mal x-Einheit. Zum Endbestand brauchst du noch den Anfangsbestand.

## Mittelwert
Das Integral geteilt durch die Breite ist die mittlere Höhe. Schieb die Fläche in Gedanken zu einem Rechteck zusammen, wie Sand, der sich glättet. Für x² auf [0; 3]: 9 : 3 = 3.

## Rotationskörper
Lass den Graphen um die x-Achse kreisen. Jeder Streifen wird zu einer dünnen Scheibe mit dem Radius f(x). Volumen: π · ∫ (f(x))² dx. Mit f(x) = {r//h} · x erhältst du die Kegelformel mit ihrem Drittel, diesmal ohne Sand.

## Wie viel Wasser führt der Bach?
Spannt eine Schnur quer über einen flachen Bach. Messt alle 20 cm die Tiefe. Nähert den Querschnitt mit Streifen an und danach mit einer Parabel, deren Integral ihr berechnet. Stoppt, wie schnell ein Stück Holz 5 m weit treibt. Querschnitt mal Geschwindigkeit ergibt Liter pro Sekunde. Wie viele Badewannen sind das in einer Minute?
