## Klug addieren
Der neunjährige Gauß soll 1 bis 100 zusammenzählen und ist nach einer Minute fertig. Er bildet Paare: 1 + 100, 2 + 99, 3 + 98. Fünfzig Paare zu je 101 ergeben 5050. Das ist die **arithmetische Reihe**: Mittelwert aus erstem und letztem Glied mal Anzahl.

::: Wie viele Glieder sind es?
? 7 + 11 + 15 + … + 87
(87 − 7) : 4 = 20 Schritte, also 21 Glieder
21 · (7 + 87) : 2 = 987
= 987
:::

Zuerst also **zählen**, dann rechnen.

## Der Trick bei der geometrischen Reihe
Schreib s = 1 + 2 + 4 + 8 + 16 und darunter das Doppelte, 2 + 4 + 8 + 16 + 32. Beim Abziehen hebt sich fast alles auf, und es bleibt s = 32 − 1 = 31. Allgemein bleibt s · (q − 1) = a₁ · (qⁿ − 1). Diesen Trick solltest du vorführen können, nicht nur die Formel.

## Unendlich viel addieren?
{1/2} + {1/4} + {1/8} + … Stell dir ein Blatt vor: erst die Hälfte färben, dann die Hälfte vom Rest. Du kommst dem ganzen Blatt beliebig nahe, überschreitest es aber nie. Die unendliche Reihe hat den Wert 1.

Das klappt genau dann, wenn |q| < 1 ist, denn dann schrumpft qⁿ gegen 0. Es bleibt s = {a₁//1 − q}.

0,777… = {7/10} + {7/100} + … mit q = {1/10}: {0,7//0,9} = {7/9}. So verwandelst du jede periodische Dezimalzahl in einen Bruch. Insbesondere ist 0,999… **genau** 1.

## Grenzwert einer Folge
| Folge | Verhalten |
| {1//n} | gegen 0 |
| {3n + 1//n + 2} | gegen 3 |
| 1,01ⁿ | wächst über alle Schranken |
| (−1)ⁿ | springt, kein Grenzwert |

Bei Brüchen teilst du Zähler und Nenner durch die höchste Potenz von n: {3n + 1//n + 2} = {3 + 1/n//1 + 2/n}. Alles mit n im Nenner geht gegen 0, übrig bleibt 3.

Genau genommen bedeutet Grenzwert 3: Egal wie schmal der Streifen um 3 ist, ab einer bestimmten Nummer liegen **alle** Glieder darin.

## Vorsicht vor dem Bauchgefühl
1 + {1/2} + {1/3} + {1/4} + … hat Summanden, die gegen 0 gehen, und wächst **trotzdem** über jede Grenze, nur sehr langsam. Kleine Summanden allein garantieren also nichts.

## Der hüpfende Ball
Lasst einen Ball aus 1 m fallen und filmt ihn vor einem Zollstock. Bestimmt aus den ersten drei Sprüngen den Faktor q. Berechnet den gesamten Weg mit der unendlichen Reihe (jede Sprunghöhe zählt für hinauf **und** hinunter, der erste Fall nur einmal). Wie kann ein Ball unendlich oft springen und doch nach wenigen Sekunden liegen bleiben? Erklärt es so, dass es jemand aus Klasse 8 versteht.
