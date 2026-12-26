## Ein Programm, das Programme prüft

Es wäre großartig: Du gibst deinen Quelltext und eine Eingabe hinein, und das Prüfprogramm sagt zuverlässig „hält an“ oder „läuft ewig“. Alan Turing bewies 1936, dass es so etwas nicht geben kann. Nicht „noch nicht“, sondern niemals.

## Der Beweis zum Nachvollziehen

Angenommen, es gäbe eine Funktion `haelt(programm, eingabe)`, die immer richtig antwortet. Dann schreiben wir:

```py norun
def gemein(p):
    if haelt(p, p):
        while True:
            pass
    else:
        return
```

Nun rufen wir `gemein(gemein)` auf.

1. Sagt haelt: „Es hält“, dann läuft gemein in die Endlosschleife. Die Antwort war falsch.
2. Sagt haelt: „Es läuft ewig“, dann endet gemein sofort. Wieder falsch.

Es gibt keine dritte Antwort. Also war die Annahme falsch. Achte beim Aufschreiben darauf, dass die Annahme am Anfang und der Widerspruch am Ende **ausdrücklich** genannt werden.

## Unentscheidbar heißt nicht aussichtslos

Für viele einzelne Programme kann man sehr wohl zeigen, dass sie anhalten. Unmöglich ist nur **ein** Verfahren für **alle**. Startet man ein Programm und wartet, erfährt man ein „hält“ sicher irgendwann. Ein „hält nie“ erfährt man so nicht. Deshalb nennt man das Halteproblem semi-entscheidbar.

| Problem | allgemein lösbar? |
| Akzeptiert dieser DEA das Wort? | ja |
| Ist die Zahl eine Primzahl? | ja |
| Tun zwei Programme dasselbe? | nein |
| Hält das Programm bei jeder Eingabe? | nein |

## Lösbar, aber wann?

Nun zu den Problemen, die theoretisch lösbar sind. Eine Schulleitung sucht für 60 Lerngruppen einen Stundenplan ohne Kollisionen. Alle Möglichkeiten zu prüfen, dauert länger als das Schuljahr. Einen fertigen Plan zu **kontrollieren**, geht in Minuten.

Genau dieser Gegensatz steckt in den Klassen:

- **P**: Lösung finden geht in polynomieller Zeit.
- **NP**: Eine vorgeschlagene Lösung lässt sich in polynomieller Zeit überprüfen.

NP steht für „nichtdeterministisch polynomiell“ und nicht für „nicht polynomiell“. P liegt in NP, denn was man schnell lösen kann, kann man auch schnell nachprüfen.

## NP-vollständig: die Schlüsselprobleme

Manche Probleme in NP sind so allgemein, dass sich **jedes** andere NP-Problem in sie übersetzen lässt. Rucksackproblem, Rundreise (mit fester Obergrenze) und Erfüllbarkeit logischer Formeln gehören dazu. Fände jemand für eines davon einen polynomiellen Algorithmus, wäre P = NP. Auf die Klärung ist seit dem Jahr 2000 eine Million Dollar ausgesetzt.

::: Exponentiell hochrechnen
? Ein Verfahren prüft alle Teilmengen und braucht für 30 Gegenstände 1 Sekunde. Wie lange für 50?
20 Gegenstände mehr bedeuten 2²⁰, also rund 1 Million mal so viel.
1 Million Sekunden durch 86 400.
= etwa 12 Tage
:::

Ein tausendmal so schneller Rechner schafft in derselben Zeit gerade einmal 10 Gegenstände mehr, denn 2¹⁰ ist rund 1000.

## Was man trotzdem tun kann

1. **Näherung**: Eine Lösung, die garantiert höchstens doppelt so teuer ist wie die beste.
2. **Heuristik**: meist gut, ohne Garantie.
3. **Spezialfall nutzen**: Bei kleinen ganzzahligen Gewichten löst dynamisches Programmieren den Rucksack flott.
4. **Schlau abbrechen**: Teillösungen verwerfen, die nicht mehr besser werden können.

## Die Rückseite: Nutzen aus der Schwere

Kryptografie lebt davon, dass bestimmte Probleme schwer sind. Beim Faktorisieren weiß man übrigens **nicht**, ob es NP-vollständig ist. Man vermutet, dass es das nicht ist.

## Sauber formulieren

- „Unentscheidbar bedeutet, dass wir den Algorithmus noch nicht kennen.“ Es ist bewiesen, dass keiner existiert. <!--wrong-->
- „NP-Probleme sind unlösbar.“ Sie sind lösbar, nur womöglich langsam. <!--wrong-->
- „Exponentiell ist ab n = 1 schlechter.“ Für kleine n kann 2ⁿ weniger sein als 1000n. <!--wrong-->
