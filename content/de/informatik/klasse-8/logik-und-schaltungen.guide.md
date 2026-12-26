## Die Waschmaschine sagt Nein

Du drückst auf Start, nichts passiert. Die Tür ist nicht ganz zu. Die Maschine läuft nur, wenn die Tür geschlossen ist UND die Starttaste gedrückt wurde UND Wasser da ist. Solche Entscheidungen trifft kein Programm, sondern oft eine kleine Schaltung, die nichts anderes kann, als Ja und Nein zu verknüpfen.

## Die Gatter als Türsteher

- **UND** ist streng: Alle müssen da sein.
- **ODER** ist großzügig: Einer genügt, zwei stören nicht.
- **NICHT** ist trotzig: Es sagt immer das Gegenteil.
- **XOR** ist eigen: genau einer, bloß nicht beide.

!gate AND OR XOR | Schaltzeichen in der amerikanischen Form mit ihren Wahrheitstabellen.

In deutschen Schulbüchern findest du häufig **Rechtecke** als Schaltzeichen. Darin steht & für UND, ≥1 für ODER, =1 für XOR und eine 1 mit kleinem Kreis am Ausgang für NICHT. Beide Schreibweisen bedeuten dasselbe.

## ODER im Alltag ist oft XOR

„Kuchen oder Eis?“ heißt am Geburtstag meist: eins von beiden. Das wäre XOR. „Wer Bruder oder Schwester hat, meldet sich“ schließt dagegen alle ein, die beides haben. Das ist das ODER der Informatik. Frag bei Textaufgaben also nach dem Fall, dass beides zutrifft.

## Eine Tabelle in Teilschritten füllen

Zu jedem Zwischenergebnis gehört eine eigene Spalte. Dann passieren kaum Fehler.

::: NICHT A ODER B
? Fülle die Wahrheitstabelle für (NICHT A) ODER B.
A=0, B=0: NICHT A ist 1, also 1.
A=0, B=1: 1 ODER 1 ergibt 1.
A=1, B=0: 0 ODER 0 ergibt 0.
A=1, B=1: 0 ODER 1 ergibt 1.
= 1, 1, 0, 1
:::

Mit einem Eingang gibt es 2 Zeilen, mit zwei Eingängen 4, mit drei schon 8. Schreib die Zeilen immer in derselben Reihenfolge auf, am besten wie Binärzahlen: 000, 001, 010, 011 und so weiter. So fehlt keine.

## Klammern ändern alles

NICHT (A UND B) ist etwas anderes als (NICHT A) UND B. Setz A = 1 und B = 1 ein: Beide liefern 0. Mit A = 0 und B = 0 sieht man den Unterschied: Das erste gibt 1, das zweite 0. Ohne Klammern gilt: NICHT bindet am stärksten, dann UND, dann ODER. Das erinnert an Punkt vor Strich.

## Rechnen mit Gattern

Verbinde zwei Eingänge mit einem XOR- und einem UND-Gatter. XOR liefert die Einerstelle, UND den Übertrag. Schon kann die Schaltung zwei Bits addieren. Sie heißt **Halbaddierer** und steckt millionenfach verfeinert in jedem Prozessor.

| A | B | Übertrag und Summe |
| 0 | 0 | 0 0 |
| 0 | 1 | 0 1 |
| 1 | 0 | 0 1 |
| 1 | 1 | 1 0 |

## Vorsicht, Fehlschluss

- „Zwei Einsen bei ODER ergeben 2.“ Es gibt nur 0 und 1, also 1. <!--wrong-->
- „NICHT (A ODER B) heißt NICHT A ODER NICHT B.“ Richtig ist NICHT A **UND** NICHT B. <!--wrong-->
- „Alle vier Zeilen brauche ich nicht, zwei reichen als Probe.“ Zwei Ausdrücke können in drei Zeilen gleich sein und in der vierten nicht. <!--wrong-->

## Aufgabe aus dem Treppenhaus

Eine Lampe hat oben und unten einen Schalter. Jede Betätigung soll das Licht umschalten. Welches Gatter beschreibt das? Es ist XOR: Bewegt man einen der beiden Schalter, wechselt der Zustand, egal wie der andere steht.
