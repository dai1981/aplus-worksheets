## Punkt für Punkt
!pixel RRRRRRR RRR0RRR RRR0RRR R00000R RRR0RRR RRR0RRR RRRRRRR | 49 Pixel, zwei Farben: Ein Bit pro Pixel genügt.

Pixel zählen, mit der Farbtiefe multiplizieren, durch 8 teilen: Das ergibt Byte.

::: Panorama vom Pilatus
? Ein Foto hat 6’000 × 4’000 Pixel und 24 Bit Farbtiefe. Wie gross ist es unkomprimiert?
6’000 × 4’000 = 24’000’000 Pixel
24 Bit sind 3 Byte
24’000’000 × 3 = 72’000’000
= 72 MB
:::

Als JPG sind es vielleicht 8 MB. Es wurde also auf etwa ein Neuntel **komprimiert**. Doppelte Breite und doppelte Höhe heisst vierfache Datenmenge.

## Helvetica bleibt scharf
Die berühmte Schrift **Helvetica** entstand 1957 in Münchenstein bei Basel. Auf dem Bildschirm ist sie keine Sammlung von Punkten, sondern eine Beschreibung aus Linien und Kurven: eine Vektorgrafik. Darum kannst du ein Bahnhofsschild und eine Fussnote aus derselben Datei machen.

| | Pixelgrafik | Vektorgrafik |
| speichert | Farbe jedes Punkts | Formen und Kurven |
| beim Vergrössern | wird eckig | bleibt scharf |
| gut für | Fotos | Logos, Schrift, Karten |

## Farben mischen
Auf dem Bildschirm mischt man **Licht**: Rot + Grün = Gelb, alle drei zusammen = Weiss. Beim Drucken mischt man Farbstoff, und da wird es immer dunkler. Halt eine starke Lupe oder einen Wassertropfen ans Display, dann siehst du die drei Farben einzeln.

## Töne abtasten
Eine CD misst 44’100-mal pro Sekunde, wie weit die Membran ausgelenkt ist. Mit 16 Bit und zwei Kanälen:

::: Eine Minute Ländlermusik
? Wie viele Byte sind das?
44’100 × 2 Byte × 2 Kanäle = 176’400 pro Sekunde
176’400 × 60 = 10’584’000
= rund 10.6 MB
:::

Warum gerade 44’100? Menschen hören bis etwa 20’000 Hertz. Man muss mindestens **doppelt** so oft messen, wie die höchste Frequenz schwingt.

## Weglassen oder schlau aufschreiben
Lauflängencode: WWWWWWRRWWWW wird 6W2R4W. Aus zwölf Zeichen werden sechs. Bei WRWRWR wird es dagegen länger: 1W1R1W1R1W1R. Verlustfrei heisst: Man bekommt alles exakt zurück (PNG, ZIP). Verlustbehaftet heisst: Weggelassenes ist **für immer** weg (JPG, MP3). Am Fraunhofer-Institut lernte MP3, leise Töne neben lauten wegzulassen, weil wir sie ohnehin nicht hören.

## Experiment
Speichert dasselbe Foto als JPG in den Qualitäten 100, 50, 10 und 1. Notiert Dateigrösse und schaut die Ränder von Buchstaben bei 400 Prozent an. Ab welcher Stufe stört es euch? Zeichnet ein Diagramm und empfehlt eine Einstellung für die Schulwebseite. Begründet mit Ladezeit **und** Aussehen.
