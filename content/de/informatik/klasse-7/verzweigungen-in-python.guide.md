## Der Türsteher im Programm

Vor einer Achterbahn steht ein Schild: „Ab 1,40 m. Darunter nur mit Begleitung ab 1,20 m.“ Die Person an der Schranke prüft Regeln der Reihe nach und lässt dich durch oder nicht. Genau das tut eine Verzweigung.

```py n
groesse = 128
if groesse >= 140:
    print("Du darfst allein fahren.")
elif groesse >= 120:
    print("Bitte mit Begleitung.")
else:
    print("Leider noch zu klein.")
---
Bitte mit Begleitung.
```

Python liest von oben nach unten und nimmt den **ersten** Zweig, dessen Bedingung stimmt. Der Rest wird übersprungen, auch wenn dort ebenfalls etwas zuträfe.

## Die Reihenfolge kann alles verderben

Vertausche im Beispiel die beiden Prüfungen. Wer 150 cm groß ist, erfüllt dann schon „>= 120“ und wird zur Begleitung geschickt. Der zweite Zweig käme nie an die Reihe. Faustregel bei Grenzen mit „mindestens“: mit der **höchsten** beginnen.

## Ein Zeichen oder zwei?

| Zeichen | Frage |
| == | gleich? |
| != | ungleich? |
| < und > | kleiner, größer? |
| <= und >= | höchstens, mindestens? |

Ein einzelnes = weist einen Wert zu, == vergleicht. Merke dir: Zum Vergleichen braucht man zwei Dinge, also zwei Striche.

## Einrückung ist Bedeutung

In vielen Sprachen sind Leerzeichen nur Zierde. In Python entscheiden sie, was zum if gehört.

```py
punkte = 3
if punkte > 10:
    print("Super!")
    print("Level geschafft.")
print("Spiel beendet.")
---
Spiel beendet.
```

Die letzte Zeile steht links am Rand und läuft deshalb immer. Vergisst du die Einrückung ganz, meldet Python einen **IndentationError**. Vergisst du den Doppelpunkt am Zeilenende, gibt es einen SyntaxError.

## Bedingungen verknüpfen

Mit `and` müssen beide Teile stimmen, mit `or` genügt einer, `not` kehrt um.

::: Freibad oder nicht?
? temperatur ist 27, regen ist False, wochenende ist False. Ist die Bedingung temperatur > 25 `and` (wochenende `or` `not` regen) wahr?
temperatur > 25 ist wahr.
`not` regen ist wahr, also ist auch die Klammer wahr.
Wahr und wahr ergibt wahr.
= ja, es geht ins Freibad
:::

Vorsicht bei Texten wie „Alter zwischen 6 und 12“. Du musst beide Grenzen nennen: `alter >= 6` und `alter <= 12`. Python erlaubt dafür auch die kurze Form `6 <= alter <= 12`.

## Teste die Ränder

Ein Programm, das bei 128 stimmt, kann bei 140 falsch sein. Such dir für jede Grenze drei Werte: knapp darunter, genau darauf, knapp darüber.

| groesse | erwartet |
| 119 | zu klein |
| 120 | mit Begleitung |
| 139 | mit Begleitung |
| 140 | allein |

## Häufige Patzer

- `if name == "Ela" or "Tom"` ist immer wahr, denn ein nicht leerer Text gilt als wahr. Richtig: beide Vergleiche ausschreiben. <!--wrong-->
- `else` mit einer Bedingung dahinter. Sonst ist sonst, dafür gibt es keine Frage mehr. <!--wrong-->
- Zahlen mit Text vergleichen: `"9" > 10` führt zu einem TypeError. Erst mit int umwandeln. <!--wrong-->

## Dein Auftrag

Schreib ein Programm, das zu einer Uhrzeit (0 bis 23) „Guten Morgen“, „Guten Tag“ oder „Guten Abend“ sagt. Lege vorher fest, wo die Grenzen liegen sollen, und schreib dir die Randwerte auf. Lass danach jemand anderen versuchen, dein Programm auszutricksen.
