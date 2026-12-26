## Geheimsprache mit der Taschenlampe

Zwei Zelte, zwei Taschenlampen, und niemand darf reden. Ihr vereinbart: einmal blinken heißt „ja“, nicht blinken heißt „nein“. Mit einer Lampe könnt ihr also zwei Nachrichten unterscheiden. Nehmt ihr eine zweite Lampe dazu, sind es schon vier: aus–aus, aus–an, an–aus, an–an. Das ist der ganze Trick, mit dem Computer Texte, Bilder und Musik speichern.

## Warum sich die Zahl verdoppelt

Schreib alle Muster für zwei Lampen auf. Für drei Lampen brauchst du diese Liste zweimal: einmal mit der neuen Lampe aus, einmal mit der neuen Lampe an.

| Bits | Muster | Anzahl |
| 1 | 0, 1 | 2 |
| 2 | 00, 01, 10, 11 | 4 |
| 3 | 000 bis 111 | 8 |
| 4 | 0000 bis 1111 | 16 |

Aus 4 mach 8, aus 8 mach 16. Wer nur addiert, landet bei 6 und wundert sich.

::: Wie viele Bit reichen?
? In einer Garderobe hängen 25 Haken. Jeder soll eine eigene Binärnummer bekommen. Wie viele Bit braucht man mindestens?
4 Bit ergeben 16 Muster, das ist zu wenig.
5 Bit ergeben 32 Muster, das reicht.
= 5 Bit, dabei bleiben 7 Muster übrig
:::

## Eine Binärzahl lesen

Über die Bits schreibst du von rechts nach links 1, 2, 4, 8, 16. Dann zählst du nur dort, wo eine 1 steht.

!bits 01101 | Rechts beginnt es immer mit der Eins.

Zur Kontrolle: Steht ganz rechts eine 1, muss die Zahl ungerade sein. Bei einer 0 ist sie gerade.

## Buchstaben als Nummern

Damit ein Computer Text speichern kann, hat jedes Zeichen eine Nummer. Im ASCII-Code trägt das große A die 65, B die 66, und so geht es das Alphabet entlang weiter. Das kleine a hat eine andere Nummer, nämlich 97. Für den Computer sind A und a also zwei verschiedene Zeichen. Das merkst du bei Passwörtern.

ASCII stammt aus den USA und kennt weder ä noch ß. Heute benutzt man meistens Unicode. Darin haben auch Umlaute, arabische Schrift, chinesische Zeichen und Emojis ihre Nummer.

## Codes ganz ohne Computer

- **Morsecode**: Buchstaben aus kurzen und langen Signalen.
- **Braille**: sechs tastbare Punkte. Jeder ist erhaben oder flach, das sind 64 Muster.
- **Strichcode** an der Supermarktkasse: Ziffern aus schmalen und breiten Streifen.
- **Flaggenalphabet** auf Schiffen: Buchstaben aus Farben und Formen.

Ein Code muss nicht geheim sein. Er ist nur eine Vereinbarung, die beide Seiten kennen.

## Pixelbilder selbst machen

Nimm kariertes Papier. 1 heißt ausmalen, 0 heißt frei lassen.

!pixel 01010 11111 11111 01110 00100 | Fünf Zeilen mit je fünf Bit ergeben ein Herz.

Erfinde ein eigenes Bild und diktiere jemandem nur die Nullen und Einsen. Kommt dasselbe heraus?

## Aufgepasst

- „Ein Byte sind zwei Bit.“ Falsch, es sind 8 Bit. <!--wrong-->
- „3 Bit sind 6 Muster, weil 2 · 3 = 6 ist.“ Falsch: 2 · 2 · 2 = 8. <!--wrong-->
- „10 ist im Binärsystem zehn.“ Falsch: Links steht der Zweier, also ist es 2. <!--wrong-->
