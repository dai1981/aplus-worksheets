## Dein Programm merkt sich etwas

Eine Variable ist ein Name für einen Wert, wie ein Aufkleber auf einem Glas. Schreibst du `alter = 13`, klebt der Aufkleber „alter“ an der 13. Eine Zeile später kann er an einer anderen Zahl kleben. Das Glas davor ist dann vergessen.

```py
taschengeld = 20
taschengeld = taschengeld + 5
eis = 1.8
print(taschengeld - eis)
---
23.2
```

In Zeile 2 steht links und rechts derselbe Name. In Mathe wäre das unmöglich. In Python heißt = aber nicht „ist gleich“, sondern **„bekommt den Wert“**. Python rechnet zuerst die rechte Seite aus und klebt das Ergebnis dann links an.

## Punkt statt Komma

Python kommt aus dem englischen Sprachraum. Kommazahlen schreibt man mit Punkt: 1.8 und nicht 1,8. Tippst du ein Komma, entsteht keine Fehlermeldung, sondern etwas Unerwartetes, nämlich ein Paar aus zwei Zahlen. Umlaute in Namen sind zwar erlaubt, die meisten schreiben aber „groesse“ statt „größe“.

## Vier Datentypen und ihr Verhalten

| Typ | Beispiel | Bedeutung |
| int | 42 | ganze Zahl |
| float | 3.5 | Kommazahl |
| str | `"42"` | Text |
| bool | True | wahr oder falsch |

Der Unterschied zwischen `42` und `"42"` ist unsichtbar, sobald man es ausgibt. Beim Rechnen merkst du ihn sofort:

```py
print(4 + 2)
print("4" + "2")
print("ha" * 3)
print(type("42"))
---
6
42
hahaha
<class 'str'>
```

Bei Zahlen addiert das Pluszeichen, bei Texten klebt es aneinander.

## input liefert immer Text

Auch wenn jemand eine Zahl tippt, kommt bei dir eine Zeichenkette an. Du musst sie umwandeln, bevor du rechnest.

```py
# input: 12
seite = int(input("Seitenlänge? "))
print("Fläche:", seite * seite)
---
Fläche: 144
```

Für Kommazahlen nimmst du `float` statt `int`. Tippt jemand „zwölf“, bricht das Programm mit einem **ValueError** ab.

## Teilen auf drei Arten

```py
print(17 / 5)
print(17 // 5)
print(17 % 5)
---
3.4
3
2
```

Der einfache Schrägstrich teilt genau und liefert immer eine Kommazahl. Der doppelte sagt, wie oft die 5 ganz hineinpasst. Das Prozentzeichen nennt den Rest. Mit Prozentrechnung hat es nichts zu tun.

::: Wie viele Minuten sind das?
? Ein Film dauert 135 Minuten. Welche zwei Rechnungen liefern Stunden und Restminuten?
135 // 60 ergibt 2.
135 % 60 ergibt 15.
= 2 Stunden und 15 Minuten
:::

## Variablen tauschen

Du willst die Werte von a und b vertauschen. Mit `a = b` und danach `b = a` haben beide denselben Wert, denn der alte von a ist überschrieben. Eine dritte Variable hilft, so wie du ein drittes Glas brauchst, um Saft und Wasser zu tauschen.

```py
a = "Saft"
b = "Wasser"
rest = a
a = b
b = rest
print(a, b)
---
Wasser Saft
```

## Namen, die funktionieren

- Buchstaben, Ziffern und Unterstrich sind erlaubt, Leerzeichen nicht.
- Am Anfang darf keine Ziffer stehen: `punkte2` geht, `2punkte` nicht.
- Groß- und Kleinschreibung zählt: `Alter` und `alter` sind zwei Variablen.
- `for`, `if` oder `print` sind schon vergeben. Such dir andere Namen.

„x1“ ist erlaubt, „anzahl_kinder“ ist besser. Nach den Ferien wirst du froh sein.
