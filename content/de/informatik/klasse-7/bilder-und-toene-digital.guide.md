## Ganz nah herangehen

Zoome auf dem Handy so weit in ein Foto hinein, bis Kästchen erscheinen. Jedes ist genau ein Pixel und hat genau eine Farbe. Mehr steckt nicht im Bild. Wenn Ermittler im Fernsehen „vergrößern!“ rufen und plötzlich ein Nummernschild lesen, ist das ein Märchen: Was nicht aufgenommen wurde, kann niemand herbeizoomen.

!pixel 0011100 0100010 1010101 1000001 1010101 1001101 0100010 0011100 | Ein Gesicht aus 7 × 8 Pixeln, für jedes genügt ein Bit.

## Rechne die Größe selbst aus

Dateigröße in Bit = Breite · Höhe · Farbtiefe. Danach durch 8 teilen, denn ein Byte hat 8 Bit.

::: Ein Profilbild
? Ein Bild hat 200 × 200 Pixel und 24 Bit Farbtiefe. Wie groß ist es unkomprimiert?
Pixel: 200 · 200 = 40 000.
24 Bit sind 3 Byte, also 40 000 · 3 = 120 000 Byte.
= 120 KB
:::

Verdoppelst du Breite **und** Höhe, vervierfacht sich die Größe. Das überrascht viele, weil sie nur an eine Richtung denken.

## Was die Farbtiefe bedeutet

| Farbtiefe | Farben |
| 1 Bit | 2, etwa Schwarz und Weiß |
| 4 Bit | 16 |
| 8 Bit | 256 |
| 24 Bit | rund 16,8 Millionen |

Bei 24 Bit bekommt jede Grundfarbe Rot, Grün und Blau 8 Bit, also Werte von 0 bis 255. (255, 255, 0) ergibt Gelb, denn auf dem Bildschirm wird Licht gemischt und keine Wasserfarbe.

## Pixel oder Vektor?

Eine Vektorgrafik speichert keine Kästchen, sondern eine Beschreibung: „Kreis, Mitte (50|50), Radius 40, rot“. Vergrößert man sie, wird einfach neu gezeichnet. Der Rand bleibt scharf. Für ein Foto vom Strand taugt das nicht, niemand kann Millionen Sandkörner als Formen aufzählen.

- Logo, Schild, Schrift, Landkarte: **Vektor** (zum Beispiel SVG)
- Foto, Scan, gemaltes Bild: **Pixel** (zum Beispiel JPG oder PNG)

## Musik in Zahlen

Schall ist eine Welle ohne Stufen. Ein Computer misst ihre Höhe viele Male in der Sekunde und schreibt die Werte auf. Wie oft gemessen wird, sagt die **Abtastrate**. Eine CD hat 44 100 Messwerte pro Sekunde, für jeden der zwei Kanäle, mit 16 Bit je Wert.

!graph 5 25 0:0 1:7 2:14 3:19 4:22 5:22 6:18 7:13 8:7 9:0 | Jede Säule ist ein Messwert. Je enger sie stehen, desto genauer folgt die Aufnahme dem Ton.

Eine Sekunde Stereo braucht damit 44 100 · 2 · 2 = 176 400 Byte. Ein Lied von drei Minuten wären fast 32 MB. Als MP3 sind es nur wenige.

## Kleiner machen: mit oder ohne Verlust

**Verlustfrei** heißt, dass man alles zurückbekommt. Bei der Lauflängencodierung schreibt man statt WWWWWSSS einfach 5W3S. Das lohnt sich bei großen einfarbigen Flächen. Bei einem bunten Foto wird es sogar länger.

**Verlustbehaftet** arbeiten JPG und MP3. Sie lassen weg, was Auge oder Ohr kaum bemerken. Speichert man ein JPG immer wieder neu, werden die Fehler sichtbar.

## Stimmt so nicht

- „24 Bit heißt 24 Farben.“ Es sind 2 hoch 24. <!--wrong-->
- „Mehr Pixel, besseres Foto.“ Licht, Linse und eine ruhige Hand zählen genauso. <!--wrong-->
- „MP3 kann ich zurück in CD-Qualität verwandeln.“ Weggelassenes ist für immer fort. <!--wrong-->

## Handarbeit

Zeichne auf Karopapier ein Symbol mit 8 × 8 Kästchen. Schreib es als Lauflängencode auf und zähle die Zeichen. Bei welchem Motiv sparst du am meisten? Tipp: Vergleiche ein Schachbrett mit einem halb schwarzen Quadrat.
