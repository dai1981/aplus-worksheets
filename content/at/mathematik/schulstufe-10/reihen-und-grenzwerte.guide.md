## Der Trick des kleinen Gauß
1 + 2 + … + 100: Schreib die Summe noch einmal verkehrt darunter. Jedes Paar ergibt 101, es sind 100 Paare, und alles ist doppelt gezählt: 100 · 101 : 2 = 5050. Das klappt bei **jeder** arithmetischen Reihe: Anzahl mal Summe aus erstem und letztem Glied, halbiert.

::: Baumstämme
? Ein Holzstoß hat unten 14 Stämme, oben 5, in jeder Reihe einen weniger. Wie viele sind es?
Reihen: 14 − 5 + 1 = 10
10 · (14 + 5) : 2
= 95
:::

## Summenzeichen lesen
Σ mit k = 1 unten und 4 oben, daneben 2k + 1: Setz der Reihe nach 1, 2, 3, 4 ein und addier: 3 + 5 + 7 + 9 = 24. Der Buchstabe k ist nur ein Zähler und kommt im Ergebnis nicht vor.

## Geometrische Reihe
S = 1 + q + q² + … + q^(n−1). Zieh q · S ab, dann hebt sich fast alles auf: S − q · S = 1 − qⁿ. Also S = {1 − qⁿ//1 − q}. Merk dir den **Trick**, nicht nur die Formel.

## Unendlich viele Summanden, endliche Summe
{1/2} + {1/4} + {1/8} + … Färb ein Quadrat halb, dann die Hälfte vom Rest und so weiter. Du füllst es immer mehr, kommst aber nie darüber hinaus: Grenzwert 1. Das geht nur, wenn q zwischen −1 und 1 liegt.
!draw 200 180 ; r 20 10 80 160 G ; r 100 10 80 80 H ; r 100 90 40 80 O ; r 140 90 40 40 S ; r 140 130 40 40 W ; t 60 95 "1/2" 16 W ; t 140 55 "1/4" 15 ; t 120 135 "1/8" 13 W | Zuerst die Hälfte, dann die Hälfte vom Rest

| Folge | Grenzwert |
| {1/n} | 0 |
| {2n + 1//n} | 2 |
| 0,9ⁿ | 0 |
| (−1)ⁿ | keiner |

## Ist 0,999… wirklich 1?
0,9 + 0,09 + 0,009 + … hat a₁ = 0,9 und q = 0,1. Summe: 0,9 : 0,9 = 1. Es fehlt nicht „ein bisschen“, es sind zwei Schreibweisen für **dieselbe** Zahl. Wer zweifelt, soll sagen, welche Zahl dazwischen liegt.

## Hüpfender Ball
Ein Ball fällt aus 1 m Höhe und springt jedes Mal auf 60 % zurück. Weg insgesamt: 1 + 2 · (0,6 + 0,36 + …) = 1 + 2 · 1,5 = 4 m. Film einen Tennisball in Zeitlupe vor einem Maßband und bestimm sein echtes q.
