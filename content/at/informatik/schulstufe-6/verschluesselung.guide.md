## Die Caesar-Scheibe
!cells A B C D E F* noidx / D E F G H I* noidx | Schlüssel 3: oben Klartext, unten Geheimtext
Schneid zwei Kreise aus, schreib auf beide das Alphabet und steck sie in der Mitte zusammen. Dreh den inneren um den **Schlüssel** weiter, und du liest nur noch ab.

::: Verschlüsseln
? DONAU mit Schlüssel 5
D → I, O → T, N → S, A → F, U → Z
= ITSFZ
:::
::: Entschlüsseln
? Schlüssel 3: KDVH
Drei zurück: K → H, D → A, V → S, H → E
= HASE
:::
Nach Z kommt wieder A. Aus X wird mit 3 ein A.

## Knacken ohne Schlüssel
Es gibt nur 25 Schlüssel, also alle durchprobieren. Oder schneller: In langen deutschen Texten ist **E** am häufigsten, rund jeder sechste Buchstabe. Steht im Geheimtext am öftesten ein H, war der Schlüssel wohl 3.

## Geheime Kabinettskanzlei
Unter Maria Theresia öffnete man in Wien jede Nacht Briefe fremder Botschafter über heißem Dampf, schrieb sie ab, entschlüsselte sie und klebte sie wieder zu. In der Früh kamen sie **pünktlich** an. Die Wiener galten als die besten Codeknacker Europas. Heute wäre das ein Bruch des Briefgeheimnisses, das in der Verfassung steht.

## Heute im Handy
| Zeichen | bedeutet |
| Schloss im Browser | niemand liest unterwegs mit |
| Ende-zu-Ende | auch der Anbieter kann nicht lesen |
| Bankomatkarte | Chip rechnet bei jedem Zahlen neu |

Das Schloss sagt nichts darüber, ob der **Besitzer** der Seite ehrlich ist. Auch Betrüger haben eines.

## Verstecken ist nicht verschlüsseln
Mit Zitronensaft schreiben, über der Lampe erwärmen: Die Nachricht wird sichtbar. Das heißt Steganografie. Wer das Blatt findet und den Trick kennt, liest alles.

## Vigenère: Caesar mit Losungswort
Nimm ein Wort statt einer Zahl, etwa BAD: also 1, 0, 3, 1, 0, 3 … So wird aus SEE: T E H. Dasselbe E wird einmal zu E und einmal zu H. Häufigkeiten zählen hilft jetzt nicht mehr so **einfach**.

## Codeknacker-Turnier
Jede Gruppe schreibt einen Satz mit 40 Buchstaben ohne Leerzeichen und verschlüsselt ihn. Tauscht. Welche Gruppe knackt am schnellsten? Mit welcher **Methode**? Warum hilft es, die Leerzeichen wegzulassen?
