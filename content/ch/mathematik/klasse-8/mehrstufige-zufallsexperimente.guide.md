## Einen Baum lesen
Jede Stufe ist eine Entscheidung des Zufalls. An den Ästen stehen die Wahrscheinlichkeiten **dieser** Stufe. Von einem Knoten aus ergeben alle Äste zusammen 1.
!ptree T:3/4 K:1/4 ; T:3/4 K:1/4 ; T:3/4 K:1/4 | Zwei Penaltys mit Trefferquote 75 % (T = Tor, K = kein Tor)

| Regel | Merksatz |
| Pfadregel | den Ästen entlang mal |
| Summenregel | verschiedene Pfade plus |

## Mit oder ohne Zurücklegen
Bei Würfeln, Münzen und Glücksrädern bleibt alles gleich. Bei Losen, Karten und Namen in einer Schachtel ändert sich der Inhalt, also ändern sich auch die Brüche auf der zweiten Stufe: ein Teil weniger im Nenner, vielleicht auch im Zähler.

::: Zwei Bauern beim Jassen
? Aus 36 Jasskarten ziehst du zwei. Wie wahrscheinlich sind es zwei Bauern (Buben)?
erste Karte: {4/36}
zweite Karte: {3/35}
{4/36} × {3/35} = {12/1260} = {1/105}
= knapp 1 %
:::

## Mindestens einmal
«Mindestens ein Treffer in drei Versuchen» hat viele Wege. Rechne lieber **keinen** Treffer: ({1/4})³ = {1/64}. Also 1 − {1/64} = {63/64}. Der Trick mit dem Gegenereignis spart dir sieben Pfade.

## Verkürzte Bäume
Bei fünf Würfen hat der ganze Baum 32 Enden. Zeichne nur die Pfade, die du brauchst. Und nutze Gruppen: Statt sechs Äste «1, 2, 3, 4, 5, 6» genügen «Sechs» und «keine Sechs».

## Unabhängig heisst ohne Gedächtnis
Nach fünfmal Rot beim Roulette ist Schwarz **nicht** wahrscheinlicher. Die Kugel weiss nichts von früher. Dieser Irrtum heisst Spielerfehlschluss und kostet weltweit viel Geld. In Schweizer Casinos ist das Spielen übrigens erst ab 18 Jahren erlaubt.

## Ein ehrliches Spiel?
Einsatz 2 Franken, zwei Würfel, bei Pasch gibt es 10 Franken. P(Pasch) = {1/6}. Auf 60 Spiele kommen im Mittel 10 Gewinne: 100 Franken Auszahlung gegen 120 Franken Einsatz. Das Spiel lohnt sich für den Veranstalter. Wie hoch müsste der Gewinn sein, damit es fair ist? 12 Franken.

## Geburtstage
Wie wahrscheinlich ist es, dass in einer Klasse mit 23 Personen zwei am selben Tag Geburtstag haben? Rechne das Gegenteil: {365/365} × {364/365} × {363/365} … Schon bei 23 Leuten liegt die Chance über 50 %. Prüft es an mehreren Klassen eures Schulhauses nach.
