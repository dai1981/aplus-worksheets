## Hausnummern ab null
!cells Bregenz Innsbruck Salzburg Linz Wien | staedte[0] ist Bregenz, staedte[4] ist Wien
```py
staedte = ["Bregenz", "Innsbruck", "Salzburg", "Linz", "Wien"]
print(staedte[2], staedte[-1], len(staedte))
print(staedte[1:3])
staedte.append("Eisenstadt")
staedte.remove("Linz")
print(len(staedte), staedte[3])
---
Salzburg Wien 5
['Innsbruck', 'Salzburg']
5 Wien
```
Fünf Elemente, höchster Index vier. staedte[5] gibt vor dem append einen **IndexError**.

## Scheiben schneiden
[1:3] nimmt Index 1 und 2. Stell dir vor, du schneidest **zwischen** den Elementen: vor Nummer 1 und vor Nummer 3.

| Ausdruck | „PALATSCHINKE“ |
| [0:3] | PAL |
| [:6] | PALATS |
| [-3:] | NKE |
| [::-1] | EKNIHCSTALAP |

## Durchgehen
```py
grade = [-3, 4, 11, -7, 0]
frost = 0
for g in grade:
    if g < 0:
        frost += 1
print(frost, max(grade) - min(grade), sum(grade) / len(grade))
---
2 18 1.0
```
Brauchst du auch die Position, nimm <b>enumerate</b>. Willst du nur die Werte, lass den Index weg, das liest sich leichter.

::: Größtes Element selbst finden
? Warum startet man mit groesste = liste[0] und nicht mit 0?
Bei lauter Minusgraden wäre 0 größer als alles.
= Dann käme 0 heraus, obwohl 0 gar nicht in der Liste steht.
:::

## Text kann man nicht umbauen
```py
wort = "Haus"
wort = "M" + wort[1:]
print(wort, wort.upper(), wort.count("a"), "au" in wort)
---
Maus MAUS 1 True
```
wort[0] = "M" ist **verboten**. Zeichenketten sind unveränderlich, du baust immer eine neue.

## Zwei Namen, eine Liste
```py
a = [1, 2]
b = a
b.append(3)
print(a, a[:] == a)
---
[1, 2, 3] True
```
b = a kopiert nicht, sondern klebt ein zweites Schild auf dieselbe Schachtel. Eine Kopie bekommst du mit a[:] oder a.copy().

## Palindrome
OTTO, RENTNER und REITTIER liest man von beiden Seiten. Schreib in höchstens drei Zeilen einen Test dafür. Schaffst du es, dass auch „Die Liebe ist Sieger, rege ist sie bei Leid“ **erkannt** wird?
