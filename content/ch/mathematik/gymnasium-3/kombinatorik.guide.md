## Zwei Fragen vor jeder Formel
!flow Reihenfolge_wichtig? ; Wiederholung_möglich? ; Formel_wählen ; klein_testen

| Fall | Anzahl |
| alle anordnen | n! |
| Reihenfolge, mit Wiederholung | nᵏ |
| Reihenfolge, ohne Wiederholung | n · (n − 1) · … (k Faktoren) |
| nur auswählen | «n über k» |

Teste deine Formel mit winzigen Zahlen: zwei aus drei Buchstaben. Von Hand AB, AC, BC: drei. Passt «3 über 2»? Ja.

## Warum «n über k» durch k! teilt
Aus 10 Leuten einen Dreiervorstand mit Ämtern: 10 · 9 · 8 = 720. Ohne Ämter zählt jede Gruppe sechsfach (3! Reihenfolgen). Also 720 : 6 = 120. Und 3 auswählen ist dasselbe wie 7 weglassen: «10 über 3» gleich «10 über 7».

::: Vier Jass-Hände
? Wie viele verschiedene Hände mit 9 aus 36 Karten gibt es? Wie viele enthalten alle vier Bauern?
«36 über 9» = 94’143’280
mit vier Bauern: noch 5 aus 32, das sind 201’376
201’376 : 94’143’280 ≈ 0.0021
= etwa jede 467. Hand
:::

Vier Bauern zählen im Schieber 200 Punkte. Jetzt weisst du, warum.

## Gleiche Dinge
Wie viele Anordnungen hat BASEL? 5! = 120. Und APPENZELL? Neun Buchstaben, P doppelt, E doppelt, L doppelt: 9! : (2 · 2 · 2) = 45’360. Teile für jede Gruppe gleicher Buchstaben. Probier es mit SCHAFFHAUSEN.

## Pascalsches Dreieck
Jede Zahl ist die Summe der zwei darüber. Begründung: Von n Leuten bin ich eine. Entweder ich bin dabei (dann fehlen k − 1 aus den übrigen) oder nicht (dann k aus den übrigen). Diese Art zu argumentieren heisst **kombinatorischer Beweis**.

In der Zeile mit 1, 5, 10, 10, 5, 1 ist die Summe 32 = 2⁵. Warum? Jede der fünf Personen kommt mit oder nicht.

## Gegenteil zählen
Vierstellige Codes mit **mindestens** einer 7: alle minus ohne 7. 10’000 − 9⁴ = 10’000 − 6’561 = 3’439. Direkt gezählt wäre es mühsam.

## Sicherheit
Ein Passwort aus 8 Kleinbuchstaben hat 26⁸ ≈ 209 Milliarden Möglichkeiten. Ein schneller Computer probiert das in Sekunden. Zwölf Zeichen aus 70 verschiedenen: 70¹² ≈ 1.4 · 10²². Länge schlägt Sonderzeichen. Rechne deinen eigenen Fall aus (ohne das Passwort zu verraten).

## Rund um den Tisch
Acht Leute an einem runden Tisch: Nur die Nachbarn zählen, nicht der Stuhl. Setz eine Person fest, ordne die übrigen: 7! = 5’040. Und wenn zwei unbedingt nebeneinander sitzen wollen? Klebe sie zusammen: 6! · 2 = 1’440.
