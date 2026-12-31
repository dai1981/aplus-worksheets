## Eine Zahl, die Winkel misst
a · b = a₁b₁ + a₂b₂ + a₃b₃. Das Resultat ist eine **Zahl**, kein Vektor. Gleichzeitig gilt a · b = |a| · |b| · cos φ.

**Warum?** Nimm das Dreieck aus a, b und a − b. Kosinussatz: |a − b|² = |a|² + |b|² − 2 · |a| · |b| · cos φ. Schreibst du die linke Seite in Komponenten aus, bleibt |a|² + |b|² − 2 · (a₁b₁ + a₂b₂ + a₃b₃). Vergleiche. Fertig.

| a · b | Winkel |
| positiv | spitz |
| null | 90° |
| negativ | stumpf |

::: Rechter Winkel?
? Ist das Dreieck A(1 | 2 | 0), B(3 | 3 | 2), C(2 | 0 | 0) bei A rechtwinklig?
AB = (2; 1; 2), AC = (1; −2; 0)
2 · 1 + 1 · (−2) + 2 · 0 = 0
= Ja.
:::

Wichtig: Beide Vektoren müssen vom **Scheitel** ausgehen. Sonst bekommst du den Nebenwinkel.

## Schatten
|b| · cos φ ist die Länge des Schattens von b auf a. So berechnet man physikalische Arbeit: Ziehst du einen Schlitten 100 m weit mit 60 N an einer Schnur, die 30° ansteigt, leistest du 60 · 100 · cos 30° ≈ 5’196 J. Nur der waagrechte Anteil zählt.

## Vektorprodukt
a × b ist wieder ein Vektor, senkrecht auf beiden. Schreib die Vektoren zweimal untereinander, streich die erste und letzte Zeile und multipliziere über Kreuz. Für a = (1; 2; 3), b = (4; 5; 6): (2 · 6 − 3 · 5; 3 · 4 − 1 · 6; 1 · 5 − 2 · 4), also (−3; 6; −3). Probe: Skalarprodukt mit a gibt −3 + 12 − 9 = 0. Mach diese Probe **immer**.

Seine Länge ist die Fläche des Parallelogramms. Halbiert ergibt sie die Dreiecksfläche im Raum, ganz ohne Höhe.

## Rechte-Hand-Regel
Daumen a, Zeigefinger b, Mittelfinger a × b. Vertauschst du a und b, zeigt er in die andere Richtung. Das Skalarprodukt dagegen ist bei Vertauschung gleich.

## Solardach
Eine Solarzelle liefert am meisten, wenn die Strahlen senkrecht auftreffen. Die Leistung ist proportional zum Kosinus des Winkels zwischen Strahl und Normale. Bei 60° Abweichung bleibt die Hälfte. In den Alpen stellt man Module deshalb steil auf: Im Winter steht die Sonne tief, Schnee rutscht ab und wirft zusätzliches Licht zurück.

## Suchmaschinen
Texte werden als Vektoren mit Hunderten von Komponenten dargestellt. Ist der Winkel zwischen zwei Texten klein, handeln sie vom Gleichen. Dieselbe Formel, nur in viel mehr Dimensionen. Berechne cos φ für (3; 0; 1) und (2; 1; 1) und deute das Ergebnis.
