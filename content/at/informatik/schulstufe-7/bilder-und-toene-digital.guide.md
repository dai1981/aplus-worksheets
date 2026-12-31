## Ein Bild ist eine Tabelle
!pixel WRRRW RRWRR RWWWR RRWRR WRRRW | 5 mal 5 Pixel, zwei Farben
Zoom in ein Foto, bis du Kästchen siehst. Jedes hat drei Zahlen: Rot, Grün, Blau, je 0 bis 255.

| Farbe | R | G | B |
| Rot-Weiß-Rot: Rot | 237 | 41 | 57 |
| Schwarz | 0 | 0 | 0 |
| Weiß | 255 | 255 | 255 |
| Gelb | 255 | 255 | 0 |

Licht mischt sich anders als Malfarbe: Rot und Grün ergeben **Gelb**.

::: Speicherbedarf
? Foto mit 4000 · 3000 Pixeln, 24 Bit Farbtiefe
4000 · 3000 = 12 000 000 Pixel
24 Bit sind 3 Byte
12 000 000 · 3 = 36 000 000
= 36 MB. Als JPEG bleiben etwa 4 MB.
:::

## Lauflängencodierung
WWWWWWSSSW wird zu 6W 3S 1W. Bei einem Logo spart das viel, bei einem Foto vom Wald nichts, weil kaum zwei Nachbarn **gleich** sind. Bei WSWSWS wird die Datei sogar länger.

| Format | Verfahren | gut für |
| PNG | verlustfrei | Logos, Bildschirmfotos |
| JPEG | verlustbehaftet | Fotos |
| SVG | Formen statt Pixel | alles, was groß gedruckt wird |
| MP3 | verlustbehaftet | Musik |

Speicherst du ein JPEG zwanzigmal, wird es immer schlechter. Heb das **Original** auf.

## Ton in Scheiben
!graph 5 20 1:10 2:16 3:19 4:16 5:10 6:4 7:1 8:4 | Messwerte einer Schallwelle, Punkt für Punkt
CD-Qualität misst 44 100-mal pro Sekunde mit 16 Bit für jedes Ohr.

::: Ein Donauwalzer
? 10 Minuten Stereo in CD-Qualität
44 100 · 2 Byte · 2 Kanäle = 176 400 Byte pro Sekunde
176 400 · 600 ≈ 106 000 000
= rund 106 MB. MP3 macht daraus etwa 10 MB.
:::
MP3 lässt weg, was dein Ohr ohnehin nicht hört, zum Beispiel leise Töne direkt neben lauten.

## Auflösung für den Druck
Für ein Plakat am Gang rechnet man mit 150 bis 300 Pixeln pro Zoll. Ein kleines Bild aus dem Netz wird groß gezogen **matschig**, denn fehlende Pixel kann niemand zurückholen. Eine KI kann sie nur erfinden.

## Metadaten
In vielen Fotos stecken Uhrzeit, Kameratyp und **Standort**. Schau in den Dateieigenschaften nach, bevor du ein Bild vom Kinderzimmer verschickst.

## Projekt
Mach dasselbe Foto in drei Qualitätsstufen und bau daraus eine Folie: Dateigröße gegen Aussehen. Ab wann sieht die Klasse einen **Unterschied**? Lasst blind abstimmen.
