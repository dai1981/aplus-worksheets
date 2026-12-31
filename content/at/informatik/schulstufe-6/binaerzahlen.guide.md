## Kartenreihe auf dem Tisch
!cells 32 16 8* 4* 2 1* noidx | 8 + 4 + 1 = 13, also 001101
Schreib die Werte auf sechs Kartons und dreh um, was du nicht brauchst. Aufgedeckt heißt 1, verdeckt 0.

::: Von 45 nach binär
? Geh von links nach rechts und frag: Passt es hinein?
32 passt, Rest 13
16 passt nicht
8 passt, Rest 5; 4 passt, Rest 1
2 passt nicht; 1 passt
= 101101
:::
Zur Kontrolle zurückrechnen: 32 + 8 + 4 + 1 = 45.

## Muster entdecken
| dezimal | binär |
| 7 | 111 |
| 8 | 1000 |
| 15 | 1111 |
| 16 | 10000 |
| 31 | 11111 |

Lauter Einser sind immer **eins weniger** als die nächste Zweierpotenz. Endet eine Binärzahl mit 1, ist sie ungerade. Häng hinten eine 0 an, und die Zahl verdoppelt sich, so wie im Zehnersystem eine Null mal zehn bedeutet.

## Warum nicht mit zehn Ziffern?
Strom an oder aus lässt sich sicher unterscheiden, auch wenn es ein bisschen flackert. Zehn verschiedene Helligkeiten wären fehleranfällig. Der Gelehrte Leibniz beschrieb das Zweiersystem schon um 1700 und fand es wunderschön, weil es nur Eins und Null braucht.

## Kilo, Mega, Giga
| | Beispiel |
| 1 Byte | ein Buchstabe |
| 5 KB | eine Seite Text |
| 4 MB | ein Handyfoto |
| 5 GB | ein Film in HD |
| 1 TB | rund 250 000 Fotos |

::: Passt das Album?
? Dein USB-Stick hat noch 3 GB frei. Du hast 600 Fotos zu je 4 MB.
600 · 4 = 2400 MB
2400 MB sind 2,4 GB
= Ja, 0,6 GB bleiben übrig.
:::
Hersteller rechnen mit 1000, manche Programme mit 1024. Darum zeigt der Computer weniger an, als auf der Schachtel steht. Dir hat niemand etwas **gestohlen**.

## Vorsicht beim Aussprechen
101 binär heißt „eins null eins“, nicht „hundertundeins“. Es ist 5.

## Zählen mit einer Hand
Daumen 1, Zeigefinger 2, Mittelfinger 4, Ringfinger 8, kleiner Finger 16. Wie weit kommst du mit einer Hand, wie weit mit beiden? Zähl laut bis 31 und achte darauf, welcher Finger sich **jedes** Mal bewegt.
