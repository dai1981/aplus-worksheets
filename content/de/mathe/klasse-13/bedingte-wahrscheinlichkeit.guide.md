## Neue Information, neue Wahrscheinlichkeit
Wie wahrscheinlich ist eine Sechs? {1/6}. Jemand schaut heimlich nach und sagt: „Es ist eine gerade Zahl.“ Jetzt sind nur noch 2, 4, 6 möglich, also {1/3}. Die Information hat den **Grundraum verkleinert**. Genau das tut P(B | A) = {P(A ∩ B)//P(A)}: Es wird nur noch innerhalb von A gerechnet.

## Und oder unter der Bedingung?
| Formulierung | gemeint |
| „ist krank und positiv“ | P(A ∩ B) |
| „von den Kranken sind … positiv“ | P(positiv \| krank) |
| „ein Positiver ist krank“ | P(krank \| positiv) |

Die letzten beiden zu vertauschen, ist ein so häufiger Denkfehler, dass er einen Namen hat: Trugschluss der **umgekehrten Bedingung**. Fast alle Spitzenbasketballer sind groß. Aber fast kein großer Mensch ist Spitzenbasketballer.

Im Baum stehen auf der zweiten Stufe schon bedingte Wahrscheinlichkeiten. In der Vierfeldertafel stehen innen Schnittmengen.

## Bayes ist nur ein umgedrehter Baum
::: Wie gut ist der Test?
? 1 % sind infiziert. Der Test erkennt 95 % davon, schlägt aber auch bei 3 % der Gesunden an. Wie wahrscheinlich ist man bei „positiv“ infiziert?
Infiziert und positiv: 0,01 · 0,95 = 0,0095
Gesund und positiv: 0,99 · 0,03 = 0,0297
Alle Positiven: 0,0392
0,0095 : 0,0392 ≈ 0,242
= nur etwa 24 %
:::

Rechne es mit 10 000 Menschen nach: 95 echte und 297 falsche Alarme. Der Test ist nicht schlecht, die Krankheit ist nur **selten**. Ein zweiter unabhängiger Test hebt den Wert auf rund 91 %.

## Unabhängig
A und B sind unabhängig, wenn das eine nichts über das andere verrät: P(B | A) = P(B), gleichwertig P(A ∩ B) = P(A) · P(B). Das prüft man **rechnerisch**, nicht nach Gefühl.

Unabhängig ist nicht dasselbe wie **unvereinbar**. Schließen sich zwei Ereignisse aus, verrät das eine sehr viel über das andere.

## Zusammenhang ist keine Ursache
In Gegenden mit vielen Störchen werden mehr Kinder geboren. Dahinter steht eine dritte Größe: ländlicher Raum. Frag bei jeder Statistik, ob eine versteckte Größe beides beeinflusst und ob die Gruppen überhaupt vergleichbar sind.

## Das Ziegenproblem
Hinter einem von drei Toren steht ein Auto. Du wählst Tor 1. Der Moderator, der alles weiß, öffnet Tor 3 mit einer Ziege und bietet dir den Wechsel an. Spielt es mit drei Bechern und einer Münze 60-mal, 30-mal mit und 30-mal ohne Wechsel. Zeichnet dann den Baum. Wo genau steckt die Information des Moderators? Und was ändert sich, wenn er das Tor **zufällig** geöffnet hat?
