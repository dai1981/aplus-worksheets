## Regeln schreiben oder Beispiele zeigen?

Versuch einmal, in Worten festzulegen, woran man eine Katze erkennt. Spitze Ohren? Haben Füchse auch. Schnurrhaare? Sieht man auf dem Foto nicht. Nach zehn Regeln gibt es immer noch Ausnahmen. Beim **maschinellen Lernen** dreht man den Spieß um: Man zeigt dem Programm Tausende Bilder mit der richtigen Antwort, und es sucht selbst nach Unterschieden.

## Lernen in drei Spielarten

| Art | Was das System bekommt |
| überwacht | Beispiele mit richtiger Lösung |
| unüberwacht | nur Daten, es bildet Gruppen |
| bestärkend | Belohnung und Strafe beim Ausprobieren |

Ein Spamfilter lernt meist überwacht. Ein Musikdienst, der Hörer mit ähnlichem Geschmack zusammenfasst, arbeitet unüberwacht. Ein Programm, das durch Millionen Partien gegen sich selbst Schach lernt, lernt bestärkend.

## Einen Entscheidungsbaum von Hand

!tree Weiche_Schale?(Gelb?(Banane,Pfirsich),Rund?(Kokosnuss,Ananas)) yn | Jede Frage soll die Menge möglichst gut teilen.

::: Welche Frage zuerst?
? Von 10 Früchten sind 5 rot. Unter den roten sind alle süß, unter den anderen keine. Außerdem wiegen 6 mehr als 100 g, darunter 3 süße. Welche Frage trennt süß und sauer besser?
„Rot?“ teilt in 5 süße und 5 saure, beide Gruppen sind rein.
„Schwerer als 100 g?“ ergibt zwei gemischte Gruppen.
= „Rot?“ ist die bessere erste Frage
:::

Genau so rechnet ein Computer: Er probiert alle Fragen durch und nimmt die, nach der die Gruppen am wenigsten gemischt sind.

## Was ein künstliches Neuron tut

Es ist keine Nervenzelle, sondern eine kleine Rechnung. Jede Eingabe wird mit einem Gewicht malgenommen, alles wird addiert, und ist die Summe groß genug, „feuert“ das Neuron.

> 0,8 · 5 + 0,2 · 10 = 6

Liegt die Schwelle bei 5, gibt es ein Signal weiter. Beim Training werden die Gewichte immer wieder ein klein wenig verändert, sodass der Fehler kleiner wird. Große Netze haben Milliarden solcher Gewichte. Deshalb kann oft niemand genau erklären, warum eine Antwort so und nicht anders ausfiel.

## Auswendig gelernt ist nicht gelernt

Wer für die Mathearbeit nur die Lösungen der alten Aufgaben auswendig kennt, scheitert an neuen Zahlen. Modelle können das auch: Sie passen perfekt zu den Trainingsdaten und versagen bei allem anderen. Das heißt **Überanpassung**. Darum hält man einen Teil der Daten zurück und testet erst am Schluss damit.

## Sprachmodelle und erfundene Fakten

Ein Chatbot berechnet, welches Wortstück wahrscheinlich als nächstes passt. Das klingt flüssig, auch wenn es falsch ist. Er kann Bücher nennen, die es nie gab. Drei Gewohnheiten schützen dich:

1. Prüfe Zahlen, Namen und Zitate in einer unabhängigen Quelle.
2. Gib keine persönlichen Daten ein, weder deine noch die von anderen.
3. Kläre, ob und wie du KI in der Schule verwenden darfst, und gib es an.

## Wenn Daten schief sind

Lernt ein Bewerbungsprogramm aus alten Entscheidungen, in denen fast nur Männer eingestellt wurden, übernimmt es dieses Muster. Es ist nicht böse, es rechnet nur. Verantwortlich bleiben die Menschen, die es bauen und einsetzen. In der EU regelt seit 2024 der AI Act, welche Einsätze verboten sind und welche streng geprüft werden müssen.

## Stimmt das wirklich?

- „KI denkt wie ein Mensch.“ Sie findet Muster in Daten. Ob dahinter Verstehen steckt, ist etwas anderes. <!--wrong-->
- „100 Prozent bei den Trainingsdaten, also perfekt.“ Es zählt, was bei neuen Daten geschieht. <!--wrong-->
- „Mehr Daten helfen immer.“ Mehr von denselben einseitigen Daten ändern nichts. <!--wrong-->
