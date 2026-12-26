## Ein Baukasten aus Potenzen
f(x) = x³ − 4x hat zwei Bausteine. Nah bei 0 bestimmt −4x das Bild, weit draußen gewinnt x³. Der Summand mit der höchsten Hochzahl entscheidet über die **Enden** des Graphen, alle anderen gestalten die Mitte.

!fn -3 3 -5 5 1 1 x^3-4*x | f(x) = x³ − 4x mit den Nullstellen −2, 0 und 2.

| Grad | Leitkoeffizient | von links nach rechts |
| ungerade | positiv | von unten nach oben |
| ungerade | negativ | von oben nach unten |
| gerade | positiv | oben und oben |
| gerade | negativ | unten und unten |

Bei ungeradem Grad **muss** es also mindestens eine Nullstelle geben.

## Nullstellen finden
Probier die Wege in dieser Reihenfolge:

1. **Ausklammern**, wenn die Zahl am Ende fehlt: x³ − 4x = x(x² − 4)
2. **Substitution**, wenn nur x⁴ und x² vorkommen: z = x²
3. **Raten und Polynomdivision:** Eine ganzzahlige Nullstelle ist Teiler der letzten Zahl.

::: Raten und teilen
? f(x) = x³ − 2x² − 5x + 6
Probieren: f(1) = 1 − 2 − 5 + 6 = 0
(x³ − 2x² − 5x + 6) : (x − 1) = x² − x − 6
x² − x − 6 = (x − 3)(x + 2)
= Nullstellen 1, 3 und −2
:::

Ein Polynom vom Grad n hat höchstens n Nullstellen.

## Wie oft zählt eine Nullstelle?
In f(x) = (x − 2)²(x + 1) ist 2 eine **doppelte** Nullstelle. Der Faktor (x − 2)² wird dort null, wechselt aber nicht das Vorzeichen. Also **berührt** der Graph die Achse nur. Bei einfachen Nullstellen geht er hindurch, bei dreifachen auch, aber mit einem flachen Knick wie bei x³.

## Skizzieren ohne Wertetabelle
Nullstellen eintragen, Vielfachheiten notieren, Enden bestimmen, y-Achsenabschnitt berechnen, dann alles mit einem Schwung verbinden. Für f(x) = −(x + 1)(x − 2)²: Nullstellen −1 (einfach), 2 (doppelt), y-Abschnitt −4, von links oben nach rechts unten.

## Symmetrie
Nur gerade Hochzahlen (auch die Zahl ohne x zählt als x⁰): symmetrisch zur y-Achse. Nur ungerade: punktsymmetrisch zum Ursprung. x³ + 1 ist also **nicht** punktsymmetrisch zum Ursprung, sondern zu (0 | 1).

## Graphen aus dem Hut
Schreibt Steckbriefe auf Zettel: „Grad 4, berührt bei −1, schneidet bei 2 und 3, kommt von unten.“ Zieht einen, skizziert und findet eine passende Gleichung. Kontrolliert mit einer Geometriesoftware. Gibt es Steckbriefe, zu denen kein Graph existiert? Schreibt zwei solche absichtlich und lasst die anderen begründen, warum es nicht geht.
