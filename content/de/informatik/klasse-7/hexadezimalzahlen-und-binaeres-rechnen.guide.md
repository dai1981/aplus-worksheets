## Farben, die mit einer Raute beginnen

Wer eine Webseite gestaltet, trifft auf Angaben wie **#FF8800**. Dahinter stecken drei Zahlen, für Rot, Grün und Blau je zwei Zeichen. FF ist die größte, 00 die kleinste. Mit 88 in der Mitte ergibt das ein kräftiges Orange. Man schreibt sie sechzehnerweise, weil zwei solche Ziffern genau ein Byte ausfüllen.

## Sechzehn Ziffern, aber woher?

Unsere zehn Ziffern reichen nicht. Also leiht man sich Buchstaben: A steht für 10, B für 11, C für 12, D für 13, E für 14, F für 15. Nach F kommt 10, und das bedeutet sechzehn.

Die linke Stelle zählt Sechzehner, die rechte Einer:

- 2C sind 2 · 16 + 12 = 44.
- A0 sind 10 · 16 + 0 = 160.
- FF sind 15 · 16 + 15 = 255.

::: Von 200 zur Hexadezimalzahl
? Schreibe 200 hexadezimal.
16 passt 12-mal in 200, denn 12 · 16 = 192.
Es bleiben 8.
12 heißt C.
= C8
:::

## Die Vierer-Regel

Zwischen binär und hexadezimal musst du nicht rechnen. Teile die Bits **von rechts** in Vierergruppen. Jede Gruppe ist eine Ziffer.

| Bits | Wert | Ziffer |
| 0111 | 7 | 7 |
| 1010 | 10 | A |
| 1101 | 13 | D |
| 1111 | 15 | F |

Aus 1010 0111 wird also A7. Fehlen vorne Stellen, füllst du mit Nullen auf: 11 0101 wird 0011 0101, das ist 35. Gelesen „drei fünf“, nicht „fünfunddreißig“, denn der Wert ist 53.

## Binär addieren wie in der Grundschule

Du schreibst untereinander und beginnst rechts. Es gibt nur vier Fälle:

- 0 + 0 schreibt 0.
- 0 + 1 schreibt 1.
- 1 + 1 schreibt 0 und merkt 1.
- 1 + 1 und der gemerkte Einser: schreibt 1 und merkt 1.

!cells Übertrag: _ 1! 1! 1! _ / Zahl_A: 0 1 0 1 1 / Zahl_B: 0 0 1 1 0 / Summe: 1* 0* 0* 0* 1* noidx | 11 + 6 = 17. Die gemerkten Einsen stehen in der obersten Zeile.

Mach danach immer die Probe im Zehnersystem. Hier: 8 + 2 + 1 = 11, dazu 4 + 2 = 6, das Ergebnis 16 + 1 = 17.

## Wenn der Platz ausgeht

Ein Speicherplatz mit 8 Bit fasst höchstens 255. Rechnest du 250 + 10, bräuchte das Ergebnis neun Stellen. Die vorderste fällt weg, und es bleibt 4. Das nennt man **Überlauf**. In alten Videospielen sprang dadurch ein Punktestand plötzlich auf null.

## Wo dir die Sechzehn begegnet

- Farbcodes in Bildbearbeitung und Webdesign
- MAC-Adressen von Netzwerkgeräten, zum Beispiel 3C:22:FB:…
- Zeichencodes: Das ä hat in Unicode die Nummer 00E4
- Fehlermeldungen, die mit 0x beginnen

## Denkfallen

- „Nach 9 kommt 10.“ Im Sechzehnersystem kommen erst noch A bis F. <!--wrong-->
- „10 ist zehn.“ Hexadezimal sind es 16, binär 2. Schreib das System dazu, wenn es unklar ist. <!--wrong-->
- „Ich fasse die Bits von links zusammen.“ Dann stimmt es nur, wenn die Anzahl durch 4 teilbar ist. <!--wrong-->
- „1 + 1 = 2, also schreibe ich 2.“ Die Ziffer 2 gibt es im Zweiersystem nicht. <!--wrong-->

## Farbrätsel

Welche Farbe hat #0000FF, welche #FFFF00, welche #FFFFFF? Antworten: Blau, Gelb, Weiß. Verändere in einem Farbwähler nur die letzten beiden Zeichen von #336600 und schau, wohin die Farbe wandert.
