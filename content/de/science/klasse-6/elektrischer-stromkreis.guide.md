## Stromausfall um 19:30 Uhr
Es macht klick, und alles ist dunkel. WLAN weg, Kühlschrank still, Aufzug steht. Erst dann merkt man, was alles am Netz hängt. Doch in der Wohnung nebenan brennt Licht. Der Fehler liegt also nur in einem Teil der Leitung. Wer Stromkreise versteht, findet ihn.

## Quelle, Leitung, Verbraucher
Jeder Stromkreis hat eine **Quelle** (Batterie, Netzteil), einen **Verbraucher** (Lampe, Motor) und **Leitungen** hin und zurück. In den Metalldrähten bewegen sich winzige Teilchen, die Elektronen.

Ein Vergleich hilft: Denk an eine Fahrradkette. Du trittst vorn, das Hinterrad dreht sich sofort. Die Kette wird nicht verbraucht, sie überträgt Energie. Reißt ein einziges Glied, steht alles.

## Schaltpläne lesen
Ein Schaltplan zeigt, **was womit verbunden ist**, nicht, wie es auf dem Tisch aussieht. Leitungen werden mit Lineal gezeichnet, Ecken rechtwinklig. Verfolge zum Prüfen mit dem Finger den Weg vom Pluspol durch alle Teile bis zum Minuspol. Kommst du an, ist der Kreis geschlossen.

## Reihe und parallel
!draw 360 200 ; - 20,50 160,50 K 3 ; - 20,50 20,150 K 3 ; - 160,50 160,150 K 3 ; - 20,150 74,150 K 3 ; - 106,150 160,150 K 3 ; o 62 50 14 Y ; o 118 50 14 Y ; r 74 138 32 24 H 3 ; t 90 188 "Reihe" 15 ; - 210,30 340,30 K 3 ; - 210,86 340,86 K 3 ; - 210,30 210,150 K 3 ; - 340,30 340,150 K 3 ; - 210,150 258,150 K 3 ; - 292,150 340,150 K 3 ; o 275 30 14 Y ; o 275 86 14 Y ; r 258 138 34 24 H 3 ; t 275 188 "parallel" 15 | Links ein einziger Weg. Rechts hat jede Lampe ihren eigenen Weg zur Batterie.

| | Reihe | parallel |
| Eine Lampe fällt aus | alle aus | die andere leuchtet weiter |
| Helligkeit von zwei Lampen | beide schwächer | beide normal |
| Vorkommen | alte Lichterkette, Taschenlampe mit Schalter | Steckdosen im Haus |

::: UND oder ODER?
? Eine Schneidemaschine darf nur laufen, wenn beide Hände je einen Schalter drücken. An der Haustür soll es klingeln, egal ob oben oder unten gedrückt wird. Wie sind die Schalter jeweils geschaltet?
Maschine: Beide müssen geschlossen sein, also liegen sie hintereinander.
Klingel: Ein geschlossener Weg genügt, also liegen sie nebeneinander.
= Maschine: Reihe (UND), Klingel: parallel (ODER)
:::

## Leiter und Isolatoren prüfen
Baue mit Batterie und LED eine Prüfstrecke. Destilliertes Wasser leitet fast nicht, Leitungswasser ein wenig, Salzwasser gut. Es kommt auf die gelösten Salze an. Weil auch dein Körper salzhaltiges Wasser enthält, ist Strom im Bad so gefährlich.

Eine LED leuchtet nur in **einer** Richtung und braucht einen Vorwiderstand. Leuchtet sie nicht, dreh sie erst um, bevor du sie wegwirfst.

## Was Strom bewirkt
- **Wärme:** Heizdraht im Toaster, Tauchsieder
- **Licht:** LED, Leuchtstoffröhre
- **Magnetismus:** Elektromotor, Türöffner, Lautsprecher
- **Chemie:** Akku laden, Metall mit Chrom überziehen

Rund um **jeden** stromdurchflossenen Draht entsteht ein Magnetfeld. Halte einen Kompass daneben und schalte ein: Die Nadel zuckt. Der Däne Ørsted bemerkte das 1820 bei einer Vorlesung.

## Sicherheit ist kein Kleingedrucktes
Schon Spannungen ab etwa 50 Volt können gefährlich sein, die Steckdose hat 230 Volt. Eine **Sicherung** unterbricht den Kreis, wenn zu viel Strom fließt, etwa beim Kurzschluss. Der **FI-Schutzschalter** merkt, wenn Strom über einen Menschen abfließt, und schaltet blitzschnell ab. Hat jemand einen Stromschlag, zuerst Sicherung raus oder Stecker ziehen, dann helfen und 112 rufen. Nie den Menschen anfassen, solange Strom fließt.

## Fehler suchen wie ein Profi
Das Lämpchen bleibt dunkel. Prüfe der Reihe nach: Batterie leer? Lampe locker oder durchgebrannt? Klemme sitzt auf der Isolierung? Schalter offen? Ändere immer nur **eine** Sache und teste dann. „Alles neu stecken“ löst vielleicht das Problem, aber du weißt nicht, was es war.

Und noch ein Denkfehler: Strom wird nicht „verbraucht“. Miss vor und hinter der Lampe: Es fließt gleich viel. Umgewandelt wird die **Energie**.

## Alarmanlage für die Keksdose
Klebe Alufolie an Deckel und Rand, sodass sich beide Stücke bei geschlossenem Deckel berühren. Wie musst du schalten, damit der Summer beim **Öffnen** ertönt? Tipp: Du brauchst einen Kontakt, der erst beim Öffnen schließt. Zeichne zuerst den Schaltplan, dann baue mit einer 4,5-V-Batterie.
