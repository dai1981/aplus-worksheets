## Ich denke mir eine Zahl zwischen 1 und 100

Fragst du „Ist es die 1? Die 2? Die 3?“, brauchst du im schlimmsten Fall fast hundert Versuche. Fragst du „Größer als 50?“, fällt mit einer Antwort die Hälfte weg. Nach höchstens sieben Fragen dieser Art hast du die Zahl. Das ist der Unterschied zwischen linearer und binärer Suche, und du hast ihn vermutlich schon als Kind gespielt.

## Binär suchen, Schritt für Schritt

!cells 4 9 13 17! 22 31 40 | Gesucht wird die 31. Zuerst schaut man in die Mitte, zur 17.

::: Die 31 finden
? Liste: 4, 9, 13, 17, 22, 31, 40. Welche Elemente prüft die binäre Suche?
Mitte ist Index 3: Dort steht 17. 31 ist größer, also rechts weiter.
Übrig sind die Indizes 4 bis 6, Mitte ist Index 5: Dort steht 31.
= zwei Vergleiche, erst 17, dann 31
:::

Das klappt nur, weil die Liste **sortiert** ist. In einem gemischten Kartenstapel verrät dir die mittlere Karte nichts über die anderen.

## Wann sich die Mühe lohnt

| Elemente | linear | binär |
| 10 | 10 | 4 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

Angegeben ist der ungünstigste Fall. Aber Sortieren kostet auch Zeit. Suchst du nur ein einziges Mal, ist einmal durchgehen schneller. Ein Wörterbuch, in dem Tausende nachschlagen, sortiert man dagegen gern.

## Drei Arten, Karten zu ordnen

Nimm sechs Spielkarten und probiere alle drei Verfahren aus. Danach vergisst du sie nicht mehr.

- **Bubblesort**: Vergleiche immer zwei Nachbarn von links nach rechts und tausche, falls nötig. Die größte Karte steigt dabei auf wie eine Luftblase.
- **Selectionsort**: Such die kleinste Karte und tausche sie auf den ersten Platz. Dann die kleinste vom Rest auf den zweiten.
- **Insertionsort**: Halte die sortierten Karten auf der Hand und stecke die nächste an die richtige Stelle. So sortieren die meisten Menschen von selbst.

## Ein Bubblesort-Durchlauf genau besehen

> 5, 2, 8, 1

1. 5 und 2: tauschen, es entsteht 2, 5, 8, 1.
2. 5 und 8: bleibt.
3. 8 und 1: tauschen, es entsteht 2, 5, 1, 8.

Jetzt sitzt die 8 richtig. Im zweiten Durchlauf braucht man sie nicht mehr anzusehen. Passiert in einem Durchlauf **kein einziger Tausch**, ist die Liste fertig, und man darf vorzeitig aufhören.

## Vergleichen kostet, Tauschen auch

Bei n Karten macht Selectionsort im ersten Durchgang n − 1 Vergleiche, im zweiten n − 2 und so weiter. Für 6 Karten sind das 5 + 4 + 3 + 2 + 1 = 15. Dafür tauscht er pro Durchgang höchstens einmal. Bubblesort tauscht oft viel mehr. Auf dem Computer benutzt man heute schnellere Verfahren wie Mergesort. Python bringt mit `sorted()` ein sehr gutes gleich mit.

## So nicht

- „Binäre Suche ist immer besser.“ In einer unsortierten Liste findet sie das Gesuchte womöglich nie. <!--wrong-->
- „Doppelt so viele Karten, doppelt so lange.“ Bei diesen drei Verfahren dauert es etwa viermal so lange. <!--wrong-->
- „Nach einem Durchlauf ist alles sortiert.“ Sicher ist nur ein einziges Element an seinem Platz. <!--wrong-->

## Wettbewerb im Klassenzimmer

Stellt euch zu acht in eine Reihe, durcheinander nach Körpergröße. Eine Person zählt Vergleiche, eine andere Tauschvorgänge. Welches Verfahren gewinnt bei beiden Zählungen? Und wie sieht es aus, wenn ihr schon fast richtig steht?
