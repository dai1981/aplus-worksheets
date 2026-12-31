## Lichtschalter zählen
Ein Schalter: an oder aus, zwei Nachrichten. Zwei Schalter: vier. Drei Schalter: acht. Jeder neue Schalter **verdoppelt**.
!graph 8 32 1_Bit:2 2_Bit:4 3_Bit:8 4_Bit:16 5_Bit:32 | So viele Werte sind möglich.

::: Wie viele Bit braucht das Alphabet?
? 26 Buchstaben, dazu Ä, Ö, Ü und ß.
26 + 4 = 30
4 Bit reichen für 16, 5 Bit für 32.
= 5 Bit
:::
Mit Groß- und Kleinbuchstaben, Ziffern und Satzzeichen wird es mehr. Darum nahm ASCII 7 Bit, das sind 128 Zeichen. Unser ß war dort noch **nicht** dabei. Heute kennt Unicode über 150 000 Zeichen.

## Lesen wie der Computer
!bits 1101 | 8 + 4 + 1 = 13
Über jeder Stelle steht ein Wert. Steht eine 1 darunter, zählt er, sonst nicht.

## Codes rundherum
| Code | wo |
| Morsezeichen | SOS ist · · · – – – · · · |
| Strichcode | auf der Milchpackung |
| QR-Code | am Schipass oder Plakat |
| Kfz-Kennzeichen | L für Linz, IM für Imst |
| Sirene | 3 Minuten Dauerton heißt Warnung |

Ein Code ist kein Geheimnis. Es ist eine **Abmachung**, die alle kennen sollen. Bei der Probe am ersten Samstag im Oktober hörst du alle Sirenensignale.

## Bilder aus 0 und 1
!pixel 0011100 0100010 1000001 1111111 1011101 1011101 1111111 | 0 weiß, 1 schwarz
Diktier dieses Haus deiner Freundin am Telefon, Zeile für Zeile. Zeichnet sie dasselbe, war euer Code eindeutig. 49 Kästchen brauchen 49 Bit.

## Bit und Byte nicht verwechseln
8 Bit sind ein Byte. Ein Buchstabe braucht meist **ein** Byte. Das Wort „Schule“ also sechs Byte oder 48 Bit.

## Irrtümer
- „Mit 4 Bit kann man 4 Sachen sagen.“ Es sind 16.
- „Die größte Zahl mit 4 Bit ist 16.“ Es ist 15, denn die 0 zählt mit.

## Geheimarmband
Fädle Perlen in zwei Farben auf. Nimm A = 00001, B = 00010, C = 00011 und so weiter. Dein Name mit fünf Buchstaben braucht 25 Perlen. Woher weiß man, an welchem Ende man zu lesen **beginnt**? Erfinde ein Startzeichen.
