## Ableiten rückwärts
Welche Funktion hat die Ableitung 2x? x². Aber auch x² + 5 und x² − 100. Darum das **+ C**. Alle Stammfunktionen sind nach oben oder unten verschobene Kopien.
!fn -3 3 -3 7 1 1 x^2 ~x^2-2 | Beide haben dieselbe Ableitung 2x.

| f | F |
| x³ | {1/4}x⁴ |
| 5 | 5x |
| {1/x} | ln x (für x > 0) |
| sin x | −cos x |

## Kontrolle kostet nichts
Leite dein Ergebnis ab. Kommt f heraus, ist es richtig. Kein anderer Teil der Analysis lässt sich so leicht überprüfen. Bei Vorzeichenfragen (sin oder −cos?) entscheidet diese Probe in drei Sekunden.

::: Anfangsbedingung
? Gesucht ist F mit F′(x) = 6x² − 4x + 1 und F(1) = 5.
F(x) = 2x³ − 2x² + x + C
F(1) = 2 − 2 + 1 + C = 5
C = 4
= F(x) = 2x³ − 2x² + x + 4
:::

## Umformen, bevor du integrierst
Eine Produktregel rückwärts gibt es nicht so einfach. Multipliziere aus: (x + 2)² ist x² + 4x + 4. Teile auf: (x³ + 5x) : x ist x² + 5. Schreib Wurzeln als Potenzen: √x wird zu {2/3} · x hoch {3/2}.

Bei linearer Verkettung teilst du durch die innere Ableitung: Aus e⁴ˣ wird {1/4} · e⁴ˣ, aus (3x + 1)⁵ wird {1/18} · (3x + 1)⁶. Das klappt nur, wenn innen etwas **Lineares** steht.

## Vom Tempo zum Weg
Ist v(t) die Geschwindigkeit, dann ist der Ort s(t) eine Stammfunktion. Bungee am Verzasca-Staudamm: 220 m hoch, ein bekannter Absprungort. Im freien Fall v(t) = 9.81 · t, also s(t) = 4.905 · t². Für 150 m braucht man ohne Luftwiderstand √(150 : 4.905) ≈ 5.5 s. Danach bremst das Seil, und die Formel gilt nicht mehr.

C hat eine Bedeutung: Es ist der Ort zur Zeit null.

## Nicht jede geht
Zu e hoch (−x²), der Glockenkurve, gibt es eine Stammfunktion, aber man kann sie nicht mit den üblichen Funktionen hinschreiben. Das ist bewiesen, nicht bloss Ungeschick. Darum benutzt man Tabellen oder den Rechner.

## Spiel zu zweit
Eine Person schreibt eine Funktion F auf und leitet sie heimlich ab. Die andere bekommt nur f und muss F finden. Wer eine Konstante vergisst, gibt einen Punkt ab. Beginnt mit Polynomen und steigert euch bis zu sin(2x) und e⁻ˣ.
