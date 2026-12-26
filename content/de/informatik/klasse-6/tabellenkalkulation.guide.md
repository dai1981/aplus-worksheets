## Der Kuchenbasar

Die 6b verkauft Kuchen für die Klassenfahrt. Statt mit Zettel und Taschenrechner arbeitet Emre mit einer Tabelle:

| Sorte (A) | Stück (B) | Preis (C) |
| Marmor | 24 | 1,50 |
| Apfel | 18 | 2,00 |
| Muffin | 40 | 1,00 |

In Zelle D2 schreibt er **=B2*C2**. Sofort steht dort 36, denn 24 · 1,50 = 36. Jetzt kommt der Teil, für den sich der Computer lohnt: Emre zieht die Formel nach unten. In D3 steht dann von allein =B3*C3, in D4 =B4*C4.

## Warum das Gleichheitszeichen so wichtig ist

Ohne = am Anfang hält das Programm deine Eingabe für einen Text. Dann steht in der Zelle wörtlich „B2*C2“. Das = heißt: „Achtung, hier wird gerechnet.“ Als Malzeichen dient das Sternchen, als Geteiltzeichen der Schrägstrich.

## Spalte zuerst, dann Zeile

Bei „Schiffe versenken“ sagst du auch erst den Buchstaben. C4 liegt in Spalte C und Zeile 4. Ein Doppelpunkt fasst einen Bereich zusammen: B2:B4 sind drei Zellen, nicht zwei.

::: Wie viele Zellen sind es?
? Wie viele Zellen umfasst der Bereich A1:C5?
Spalten: A, B, C, das sind 3.
Zeilen: 1 bis 5, das sind 5.
= 3 · 5 = 15 Zellen
:::

## Drei Funktionen reichen weit

- **=SUMME(D2:D4)** addiert alle Einnahmen: 36 + 36 + 40 = 112.
- **=MITTELWERT(D2:D4)** teilt diese Summe durch die Anzahl der Zahlen.
- **=MAX(B2:B4)** nennt die größte Stückzahl, hier 40. Das Gegenstück heißt MIN.

Auf Deutsch eingestellte Programme trennen Angaben mit einem Semikolon, denn das Komma ist schon für Zahlen wie 1,50 vergeben.

## Was wäre, wenn …?

Der Elternrat schlägt vor, den Apfelkuchen für 2,50 € zu verkaufen. Emre ändert **eine** Zelle, nämlich C3. Alles andere rechnet sich selbst neu: D3 wird 45, die Summe 121. Darum schreibt man in Formeln Zellnamen und keine festen Zahlen. Hättest du =18*2 getippt, würde sich gar nichts ändern.

## Das passende Diagramm

- Säulen oder Balken: Mengen vergleichen, etwa verkaufte Stücke pro Sorte.
- Linie: etwas verändert sich im Lauf der Zeit, etwa die Einnahmen von Montag bis Freitag.
- Kreis: Teile eines Ganzen, etwa welcher Anteil des Geldes auf welche Sorte entfällt.

Eine Linie zwischen „Marmor“ und „Apfel“ wäre Unsinn, denn dazwischen gibt es nichts.

## Fehlermeldungen lesen

| Anzeige | Bedeutung |
| ##### | Die Spalte ist zu schmal. |
| #DIV/0! | Du teilst durch 0 oder durch eine leere Zelle. |
| #NAME? | Ein Funktionsname ist falsch geschrieben. |

Keine Panik bei Rautezeichen: Zieh die Spalte breiter, und die Zahl ist wieder da.

## Hier hakt es oft

- „=SUMME(B2;B4)“ statt „B2:B4“. Mit Semikolon zählen nur die beiden genannten Zellen, B3 wird ausgelassen. <!--wrong-->
- Die Summe liegt im eigenen Bereich, etwa =SUMME(D2:D5) in Zelle D5. Das Programm meldet einen Zirkelbezug. <!--wrong-->
- Einheiten mit in die Zelle tippen, etwa „24 Stück“. Damit kann das Programm nicht rechnen. Schreib die Einheit in die Überschrift. <!--wrong-->
