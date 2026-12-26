## Ableiten im Rückwärtsgang
Du kennst die Geschwindigkeit und suchst den Weg. Du kennst die Zuflussrate und suchst die Wassermenge. Gesucht ist eine Funktion F, deren Ableitung f ist. F heißt **Stammfunktion**.

Die beste Nachricht: Du kannst dich **immer selbst kontrollieren**. Leite F ab. Kommt f heraus, ist alles richtig.

## Hochzahl plus eins, dann teilen
| f(x) | F(x) |
| x⁴ | {x⁵//5} |
| 6x² | 2x³ |
| 7 | 7x |
| {1//x²} = x^−2 | −{1//x} |
| √x | {2/3}x√x |
| {1//x} | ln\|x\| |

Die Regel versagt nur bei x^−1, denn dort müsste man durch 0 teilen. Genau da springt der Logarithmus ein.

Beim Ableiten: mal Hochzahl, dann minus eins. Beim Aufleiten umgekehrt **und in umgekehrter Reihenfolge**: plus eins, dann teilen.

## Das geheimnisvolle C
x², x² + 5 und x² − 100 haben alle die Ableitung 2x. Ihre Graphen sind nur nach oben oder unten verschoben. Eine Stammfunktion ist also nie allein. Mit + C schreibst du die ganze Familie auf.

::: C bestimmen
? f(x) = 3x² − 4x. Gesucht ist F mit F(2) = 5.
F(x) = x³ − 2x² + C
F(2) = 8 − 8 + C = 5
= F(x) = x³ − 2x² + 5
:::

In Sachaufgaben ist C meist der Anfangswert: Wie viel war zu Beginn schon im Tank?

## Lineare Verkettung
e^(3x) abgeleitet ergibt 3e^(3x). Also muss die Stammfunktion {1/3}e^(3x) heißen. Allgemein teilst du durch die **innere Ableitung**, solange innen nur mx + b steht. (2x + 1)⁴ wird zu {(2x + 1)⁵//10}, denn 5 · 2 = 10.

Bei e^(x²) klappt das nicht. Zu dieser harmlos aussehenden Funktion gibt es überhaupt keine Stammfunktion aus bekannten Bausteinen.

## Vorzeichen bei Sinus und Kosinus
Aus cos x wird sin x, aus sin x wird **−cos x**. Merkhilfe: Beim Ableiten bekommt der Kosinus das Minus, beim Aufleiten der Sinus.

## Was es nicht gibt
Eine Produkt- oder Quotientenregel zum Aufleiten existiert nicht. {x³//3} · {x²//2} ist **keine** Stammfunktion von x² · x. Multipliziere erst aus: x³ wird zu {x⁴//4}.

## Vom Tacho zum Kilometerstand
Schreibt bei einer Fahrt (als Beifahrer!) alle 30 Sekunden die Geschwindigkeit auf. Rechnet in m/s um und passt für einen Abschnitt eine einfache Funktion v(t) an. Bildet eine Stammfunktion und sagt damit den zurückgelegten Weg voraus. Vergleicht mit dem Kilometerzähler. Welche Bedeutung hat hier C, und warum könnt ihr es für die gefahrene **Strecke** ignorieren?
