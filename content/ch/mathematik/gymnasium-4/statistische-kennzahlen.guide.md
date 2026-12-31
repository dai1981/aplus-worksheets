## Lage und Streuung
Zwei Zahlen sagen mehr als eine. Zwei Flüsse sind im Mittel 80 cm tief. Der eine überall, der andere meistens 30 cm mit einem 3 m tiefen Loch. Der Mittelwert allein ist gefährlich.

| Mass | reagiert auf Ausreisser |
| Mittelwert | stark |
| Median | kaum |
| Spannweite | extrem |
| Quartilsabstand | kaum |

## Standardabweichung von Hand
::: Fünf Laufzeiten
? 11, 12, 14, 15, 18 Minuten. Berechne Mittelwert und σ.
Mittelwert 70 : 5 = 14
Abweichungen −3, −2, 0, 1, 4
Quadrate 9, 4, 0, 1, 16: Summe 30
30 : 5 = 6
= 14 min und √6 ≈ 2.45 min
:::

Warum quadrieren? Die Abweichungen ergeben zusammen **immer** null. Das Quadrat macht alle positiv, und grosse Ausreisser zählen besonders. Die Wurzel am Schluss bringt die Einheit zurück.

Taschenrechner bieten zwei Varianten: geteilt durch n (alle Daten) oder durch n − 1 (Stichprobe, aus der man auf mehr schliessen will). Schau, welche verlangt ist.

## Was passiert, wenn …?
Addierst du zu jedem Wert 5, verschieben sich Mittelwert und Median um 5, σ bleibt gleich. Multiplizierst du alles mit 2, verdoppeln sich alle drei. Die Varianz wird viermal so gross. Damit rechnest du °C in °F um, ohne die Daten nochmals einzugeben.

## Faustregel bei Glocken
!bell 170 6 164:176 | Beispiel Körpergrösse: Rund 68 % liegen höchstens eine, 95 % höchstens zwei Standardabweichungen vom Mittel entfernt.

Das gilt nur bei ungefähr symmetrischen, glockenförmigen Daten. Einkommen gehören nicht dazu. Dort ist der Median ehrlicher.

## Noten
In der Schweiz ist 6 die beste Note, 4 genügend. 4.5, 5, 3.5, 5.5 und 4 ergeben 22.5 : 5 = 4.5. Zählt eine Prüfung doppelt, zählst du sie zweimal und teilst durch die Summe der **Gewichte**. Welche Note brauchst du in der letzten Prüfung für einen Schnitt von 4.75? Bei sechs Prüfungen total 28.5, also 28.5 − 22.5 = 6. Oh.

In der Maturität reicht der Schnitt allein nicht: Ungenügende Noten müssen doppelt kompensiert werden. Eine 3 braucht also Pluspunkte im Wert von 2 bei anderen Fächern.

## Zusammenhang ist nicht Ursache
Kantone mit mehr Störchen haben vielleicht mehr Geburten. Bringt also der Storch die Babys? Dahinter steckt ein drittes Merkmal, etwa die ländliche Lage. Frag bei jeder Korrelation: Könnte es umgekehrt sein? Gibt es einen gemeinsamen Grund? Oder ist es Zufall?

## Daten prüfen
Lade beim Bundesamt für Statistik oder auf opendata.swiss einen Datensatz herunter. Berechne die fünf Kennzahlen mit einer Tabellenkalkulation (=MITTELWERT, =MEDIAN, =STABW.N). Schreib danach zwei Schlagzeilen, eine sachliche und eine reisserische. Beide müssen wahr sein. Das zeigt, wie viel Macht in der Auswahl steckt.
