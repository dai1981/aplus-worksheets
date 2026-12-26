## Der Getränkeautomat als Vorbild

Ein Saft kostet 2 €. Der Automat nimmt nur 1-€- und 2-€-Münzen. Er muss sich nicht merken, wer wann was eingeworfen hat. Ihm genügt eine einzige Angabe: Wie viel fehlt noch? Dafür reichen drei Zustände.

!net A=50,70,@0_€ B=182,70,@1_€ C=314,70,!bezahlt A>B:1_€ B>C:1_€ 364x140 | Jede Münze führt zu einem neuen Zustand. Der Pfeil für 2 € von 0 € direkt zu „bezahlt“ fehlt noch, zeichne ihn dazu.

Das ist der Grundgedanke: Ein Automat hat **kein Gedächtnis außer seinem Zustand**. Was man wissen muss, steckt darin, wo man gerade steht.

## Eine Tabelle statt vieler Pfeile

Wenn die Zeichnung unübersichtlich wird, hilft die Übergangstabelle. Dieser Automat prüft, ob eine Binärzahl durch 3 teilbar ist. Der Zustand merkt sich den Rest.

| Zustand | 0 | 1 |
| r0 (Start, Ende) | r0 | r1 |
| r1 | r2 | r0 |
| r2 | r1 | r2 |

::: Ist 110 (also 6) durch 3 teilbar?
? Verfolge die Eingabe 1, 1, 0 in der Tabelle.
r0 und 1 führt nach r1.
r1 und 1 führt nach r0.
r0 und 0 führt nach r0.
= Der Automat endet in r0, das ist der Endzustand: Ja
:::

Probiere 101, also 5. Du landest in r2. Der Rest 2 stimmt.

## Selbst einen Automaten bauen

Aufgabe: Alle Wörter aus a und b, die **aa** enthalten.

1. Frag dich, was man sich merken muss. Hier: Wie viel von „aa“ habe ich schon?
2. Daraus werden Zustände: nichts, ein a, geschafft.
3. Überlege für jeden Zustand, was a und was b bewirkt. Kommt nach einem a ein b, geht es zurück zu „nichts“.
4. Aus „geschafft“ führt nichts mehr hinaus. Beide Zeichen bleiben dort.
5. Teste mit einem Wort, das passt, und mit einem, das knapp nicht passt: baab und abab.

## Was heißt hier Sprache?

Eine formale Sprache ist einfach eine **Menge von Wörtern**, für die eine Regel gilt. „Alle Postleitzahlen“ ist eine: genau fünf Ziffern. „Alle Uhrzeiten im Format hh:mm“ ist auch eine. Bedeutung spielt keine Rolle, nur die Form. Deshalb kann ein Computer sie prüfen.

Python nutzt das bei jedem Start. Bevor eine Zeile läuft, wird kontrolliert, ob der Text überhaupt zur Sprache Python gehört. Falls nicht, erscheint der SyntaxError.

## Wo Automaten arbeiten

- Ampelanlagen und Fahrstühle
- Figuren in Spielen: patrouillieren, verfolgen, fliehen
- Eingabefelder, die eine IBAN oder Mailadresse auf ihre Form prüfen
- die Suche nach Mustern in Texten (reguläre Ausdrücke)

## Wo sie versagen

Ein Automat soll prüfen, ob auf beliebig viele a genauso viele b folgen. Dafür müsste er mitzählen, wie viele a es waren. Mit einer festen Zahl von Zuständen kann er aber nur bis zu einer festen Grenze zählen. Diese Sprache schafft kein endlicher Automat. In der Oberstufe lernst du stärkere Maschinen kennen.

## Prüfe dich

- „Ein Automat muss alle Zustände durchlaufen.“ Nein, manche werden bei einem bestimmten Wort nie betreten. <!--wrong-->
- „Der Startzustand kann kein Endzustand sein.“ Doch. Dann gehört sogar das leere Wort zur Sprache. <!--wrong-->
- „Fehlt ein Pfeil, bleibt er stehen und akzeptiert.“ Fehlt ein Übergang, wird das Wort abgelehnt. <!--wrong-->
