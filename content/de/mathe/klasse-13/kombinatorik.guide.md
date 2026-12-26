## Zwei Fragen sortieren alles
Zählen klingt leicht, bis die Zahlen groß werden. Stell dir jedes Problem als Urne vor, aus der du k-mal ziehst, und frag:

1. Ist die **Reihenfolge** wichtig?
2. Darf sich etwas **wiederholen**?

| | mit Wiederholung | ohne Wiederholung |
| Reihenfolge zählt | nᵏ | n · (n − 1) · … |
| Reihenfolge egal | seltener Fall | n über k |

PIN: Reihenfolge ja, Wiederholung ja, 10⁴ = 10 000. Siegertreppchen aus 8 Läufern: 8 · 7 · 6 = 336. Drei Delegierte aus 8 Personen: 336 : 6 = 56.

## Warum durch 6?
Aus den drei Personen A, B, C kann man 3! = 6 Reihenfolgen bilden. Fürs Treppchen sind das sechs verschiedene Ergebnisse, für die Delegation ist es immer dieselbe Gruppe. Darum teilst du die geordneten Auswahlen durch k!. Mehr steckt im Binomialkoeffizienten nicht.

::: Lotto
? 6 aus 49: Wie viele Tipps gibt es?
49 · 48 · 47 · 46 · 45 · 44 = 10 068 347 520
durch 6! = 720
= 13 983 816
:::

Würde jemand jede Sekunde einen neuen Tipp ausfüllen, dauerte es über 160 Tage.

## Symmetrie nutzen
„8 über 3“ ist so groß wie „8 über 5“: Wer drei auswählt, lässt fünf übrig. Rechne deshalb immer mit der kleineren Zahl. Und „n über 0“ ist 1, denn nichts auszuwählen geht auf genau eine Weise.

Im **Pascalschen Dreieck** ist jede Zahl die Summe der beiden darüber. Sieh dir eine bestimmte Person an: Entweder ist sie dabei oder nicht. Mehr Begründung braucht es nicht.

## Gleiche Buchstaben
BANANE hat 6 Buchstaben, aber A und N kommen je zweimal vor. 6! = 720 zählt jedes Wort viermal. Also 720 : (2 · 2) = 180.

## Teile das Problem
Eine Mannschaft aus 1 von 3 Torleuten **und** 5 von 12 Feldspielern: 3 · 792 = 2376. „Und“ bedeutet mal. „Oder“ (zwei Fälle, die sich ausschließen) bedeutet plus. „Mindestens eine“ zählst du über das Gegenteil: alle Auswahlen minus die ohne.

## Vom Zählen zur Wahrscheinlichkeit
Vier Richtige im Lotto: „6 über 4“ mal „43 über 2“, durch alle Tipps: 15 · 903 : 13 983 816 ≈ 0,00097, also rund 1 : 1000. Voraussetzung ist, dass alle Fälle **gleich wahrscheinlich** sind.

## Wie sicher ist euer Passwort?
Berechnet die Zahl der Möglichkeiten für 8 Kleinbuchstaben, für 8 gemischte Zeichen (etwa 90 zur Wahl) und für 5 zufällige Wörter aus einer Liste mit 7000. Ein Programm testet eine Milliarde Varianten pro Sekunde. Wie lange braucht es jeweils im schlimmsten Fall? Was bringt mehr: ein Sonderzeichen oder vier Buchstaben zusätzlich? Leitet daraus eine Empfehlung für Mitschüler ab.
