## Laplace: alles gleich möglich
Bei Würfel, Münze und gut gemischten Karten sind alle Ausgänge gleich wahrscheinlich. Dann gilt: günstige durch mögliche. Beim Schnapsen gibt es 20 Karten, 4 davon sind Asse: {4/20} = 20 %. Beim Reißnagel gilt die Regel **nicht**.

## Das Gegenereignis spart Arbeit
„Mindestens ein Sechser bei zwei Würfen“ hat viele Fälle. Das Gegenteil hat nur einen: gar kein Sechser. {5/6} · {5/6} = {25/36}. Also ist die Wahrscheinlichkeit 1 − {25/36} = {11/36}, rund 31 %.

## Baumdiagramm
!tree Start(rot(rot,blau),blau(rot,blau)) | Zweimal ziehen, vier mögliche Wege.

Schreib an jeden Ast seine Wahrscheinlichkeit. Entlang eines Pfades **mal**, verschiedene Pfade **plus**. An jeder Verzweigung müssen die Äste zusammen 1 ergeben.

::: Ohne Zurücklegen
? In der Dose sind 3 rote und 2 blaue Kugeln. Du ziehst zwei. Wie wahrscheinlich sind beide rot?
Erster Zug: {3/5}
Zweiter Zug: {2/4}, denn eine rote fehlt
{3/5} · {2/4} = {6/20}
= {3/10} = 30 %
:::

Mit Zurücklegen wären es {9/25} = 36 %. Beim zweiten Zug ändern sich **Zähler und Nenner**, das vergessen viele.

## Zwei Würfel, 36 Fälle
| Summe | Fälle | Chance |
| 2 | 1 | {1/36} |
| 7 | 6 | {6/36} |
| 12 | 1 | {1/36} |

Die Sieben hat die meisten Kombinationen. Darum bringt sie bei vielen Brettspielen etwas Besonderes. (2, 5) und (5, 2) sind zwei Fälle, auch wenn man sie den Würfeln nicht ansieht. Mit zwei verschiedenen Farben wird es klar.

## Lotto
Beim österreichischen Lotto „6 aus 45“ gibt es 8 145 060 verschiedene Tipps. Würdest du jede Minute einen ausfüllen, bräuchtest du mehr als 15 Jahre. Rechne nach! Und überleg, warum trotzdem fast jede Woche jemand gewinnt.
