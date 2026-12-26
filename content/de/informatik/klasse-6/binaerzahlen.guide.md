## Zählen wie ein Kilometerzähler

Stell dir einen alten Kilometerzähler vor, auf dessen Rädchen nur zwei Ziffern stehen: 0 und 1. Das rechte Rad springt von 0 auf 1. Beim nächsten Schritt hat es keine Ziffer mehr übrig, also springt es zurück auf 0 und schiebt das Rad links daneben eins weiter. So entsteht 1, 10, 11, 100, 101, 110, 111, 1000.

Genau das kennst du von 9 auf 10 oder von 99 auf 100. Nur passiert es im Zweiersystem viel öfter.

## Von der Binärzahl zur Dezimalzahl

Jede Stelle ist doppelt so viel wert wie die rechts daneben. Schreib die Werte darüber und zähle, was eingeschaltet ist.

!bits 10110 | 16 und 4 und 2 sind eingeschaltet, 8 und 1 nicht.

Sprich beim Üben nicht „zehntausendeinhundertzehn“, sondern „eins null eins eins null“. Sonst hört dein Kopf die falsche Zahl.

## Zurück mit der Waage

Für den umgekehrten Weg hilft eine Balkenwaage mit Gewichten von 32, 16, 8, 4, 2 und 1 Gramm, von jedem genau eines.

::: 45 im Zweiersystem
? Welche Gewichte ergeben zusammen 45?
32 passt hinein, es bleiben 13.
16 ist zu schwer.
8 passt, es bleiben 5.
4 passt, es bleibt 1.
2 ist zu schwer, 1 passt.
= 101101
:::

Jedes nicht benutzte Gewicht bekommt eine 0. Vergisst man sie, verrutschen alle Stellen dahinter.

Eine Probe geht schnell: 32 + 8 + 4 + 1 = 45.

## Bit, Byte und die großen Einheiten

Ein Byte sind 8 Bit. Darüber geht es in Tausenderschritten weiter, wie bei Gramm und Kilogramm.

| Einheit | ungefähr so viel wie |
| 1 Byte | ein Buchstabe |
| 1 KB | eine halbe Seite Text |
| 1 MB | ein mittelgroßes Foto oder eine Minute Musik |
| 1 GB | ein Film in einfacher Qualität |
| 1 TB | tausend solcher Filme |

Manche Programme rechnen mit 1024 statt mit 1000. Dafür gibt es eigene Namen: Kibibyte (KiB) und Mebibyte (MiB). Deshalb zeigt ein Computer für einen Stick mit 32 GB manchmal nur etwa 30 an. Es fehlt nichts, er zählt nur in größeren Portionen.

## Verdoppeln mit einer Null

Hänge rechts eine 0 an, und die Zahl verdoppelt sich: 101 ist fünf, 1010 ist zehn. Streichst du die letzte Stelle, wird halbiert. Bei einer ungeraden Zahl fällt dabei der Rest weg. Im Zehnersystem macht eine angehängte Null übrigens aus 5 eine 50. Dort verzehnfacht sie.

## Stolpersteine

- Man fängt links mit 1 an zu zählen. Die 1 gehört aber **ganz nach rechts**. <!--wrong-->
- „KB und Kb sind gleich.“ Das große B steht für Byte, das kleine für Bit. Ein Anschluss mit 100 Mbit/s schafft höchstens 12,5 MB in der Sekunde. <!--wrong-->
- „Mit 8 Bit kann ich bis 256 zählen.“ Es gibt 256 verschiedene Zahlen, aber die erste ist die 0. Die größte ist also 255. <!--wrong-->

## Rechnen mit den Fingern

Halte eine Hand hoch. Der Daumen zählt 1, der Zeigefinger 2, der Mittelfinger 4, der Ringfinger 8, der kleine Finger 16. Ausgestreckt heißt eingeschaltet. Mit einer Hand kommst du so bis 31, mit beiden bis 1023. Zeig einmal dein Alter und lass es jemanden ablesen.
