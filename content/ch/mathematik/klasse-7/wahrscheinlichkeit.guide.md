## Alle Möglichkeiten sehen
Zwei Würfel: 6 × 6 = 36 gleich wahrscheinliche Ergebnisse. Die Summe 7 entsteht auf sechs Arten, die 12 nur auf eine. P(7) = {6/36} = {1/6}, P(12) = {1/36}. «Es gibt elf mögliche Summen, also je {1/11}» ist falsch, weil die Summen nicht gleich häufig sind.

| Summe | Anzahl Wege |
| 2 oder 12 | je 1 |
| 4 oder 10 | je 3 |
| 6 oder 8 | je 5 |
| 7 | 6 |

## Das Gegenteil ist oft einfacher
«Mindestens eine Sechs mit zwei Würfeln»: Rechne das Gegenereignis «keine Sechs»: {5/6} × {5/6} = {25/36}. Also 1 − {25/36} = {11/36}. Beim Wort **mindestens** lohnt es sich fast immer, umgekehrt zu denken.

## Baumdiagramme
!ptree R:3/5 B:2/5 ; R:3/5 B:2/5 ; R:3/5 B:2/5 | Zwei Züge **mit** Zurücklegen aus einer Dose mit 3 roten und 2 blauen Kugeln

Entlang der Äste **mal**, verschiedene Wege **plus**. Zweimal Rot: {3/5} × {3/5} = {9/25}. Genau einmal Rot: {3/5} × {2/5} + {2/5} × {3/5} = {12/25}. Alle Wege zusammen müssen 1 ergeben. Das ist deine Probe.

## Ohne Zurücklegen
Nimmst du die erste Kugel nicht zurück, ändert sich die zweite Stufe. Nach Rot sind noch 2 rote von 4 da.

::: Ämtli auslosen
? In einer Gruppe sind 4 Mädchen und 3 Buben. Zwei Namen werden gezogen. Wie wahrscheinlich sind es zwei Mädchen?
{4/7} × {3/6} = {12/42}
= {2/7}, also rund 29 %
:::

## Stimmt das Bauchgefühl?
Beim Schweizer Zahlenlotto zieht man 6 aus 42 Zahlen, dazu kommt eine Glückszahl von 1 bis 6. Für alles zusammen gibt es über 31 Millionen Möglichkeiten. Würdest du jede Woche zwei Tipps abgeben, müsstest du im Mittel rund 300’000 Jahre warten. Die Zahlen von letzter Woche sind übrigens genauso wahrscheinlich wie alle anderen.

## Selbst simulieren
Schreib ein kleines Programm oder nutze eine Tabelle: 1’000-mal zwei Würfel werfen und Summen zählen. Zeichne ein Säulendiagramm. Es bekommt die Form eines Dachs mit der Spitze bei 7. Vergleiche mit der Theorie aus der Tabelle oben. Wie gross sind die Abweichungen bei 100 Würfen und wie gross bei 10’000?
