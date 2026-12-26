## Die Schaukel, die niemand wollte

Ein bekannter Cartoon zeigt, wie ein Kunde eine Schaukel beschreibt, der Projektleiter sie versteht, die Entwicklerin sie baut und was am Ende gebraucht worden wäre: ein Autoreifen an einem Seil. Die teuersten Fehler sind selten Tippfehler. Es sind **Missverständnisse**, die erst spät auffallen.

## Anforderungen, die man prüfen kann

„Die App soll schnell sein.“ Wie willst du das testen? Besser: „Die Suche liefert bei 10 000 Einträgen in höchstens einer Sekunde ein Ergebnis.“ Man trennt:

- **funktionale** Anforderungen: was das System tut,
- **nichtfunktionale**: wie gut es das tut (Tempo, Sicherheit, Bedienbarkeit).

In agilen Teams schreibt man User Storys: „Als Trainerin möchte ich Abwesende markieren, damit ich weiß, wen ich anrufen muss.“ Der Teil nach „damit“ ist der wichtigste. Er zeigt, ob es vielleicht eine einfachere Lösung gibt.

## Wasserfall und Scrum nebeneinander

| | Wasserfall | Scrum |
| Plan | einmal am Anfang | laufend |
| erste lauffähige Version | gegen Ende | nach dem ersten Sprint |
| Änderungswunsch | teuer | eingeplant |

Keines ist grundsätzlich besser. Eine Steuerung für Herzschrittmacher braucht lückenlose Dokumentation und Freigaben. Eine Vereins-App profitiert von schnellen Rückmeldungen.

In Scrum gibt es drei Rollen: Der **Product Owner** ordnet, was am wichtigsten ist. Das **Entwicklungsteam** entscheidet, wie viel es schafft und wie. Der **Scrum Master** räumt Hindernisse aus dem Weg.

## Testfälle systematisch finden

::: Eintrittspreis
? Unter 6 frei, 6 bis 17 Jahre 5 €, ab 18 Jahren 9 €. Welche Alter testest du?
Äquivalenzklassen: je ein Wert aus jeder Gruppe, etwa 3, 10, 40.
Grenzwerte: 5 und 6, 17 und 18.
Ungültige Eingaben: −1 und „abc“.
= mindestens neun Tests
:::

Solche Tests kann man aufschreiben und bei jeder Änderung automatisch laufen lassen:

```py
def preis(alter):
    if alter < 0:
        raise ValueError("Alter")
    if alter < 6:
        return 0
    return 5 if alter < 18 else 9

assert [preis(a) for a in (3, 5, 6, 10, 17, 18, 40)] == [0, 0, 5, 5, 5, 9, 9]
print("alle Tests bestanden")
---
alle Tests bestanden
```

**Black-Box** heißt: Man kennt nur die Beschreibung. **White-Box** heißt: Man schaut in den Code und achtet darauf, dass jeder Zweig mindestens einmal durchlaufen wird.

## Versionsverwaltung im Team

Mit Git speichert ihr Zwischenstände mit einer kurzen Begründung. Drei Regeln ersparen Tränen:

1. Kleine Commits mit einer Aussage: „Preis für Kinder unter 6 ergänzt“, nicht „Änderungen“.
2. Neue Funktionen in einem eigenen Branch. Der Hauptzweig läuft immer.
3. Vor dem Zusammenführen liest jemand anderes mit.

Ein Konflikt entsteht, wenn zwei Leute dieselbe Zeile geändert haben. Git fragt dann nach. Es entscheidet nicht heimlich.

## Die passenden Diagramme

- Anwendungsfalldiagramm: Wer nutzt was?
- Klassendiagramm: Woraus besteht es?
- Sequenzdiagramm: Wer ruft wen in welcher Reihenfolge auf?
- Zustandsdiagramm: Wie verändert sich ein Objekt?

Zeichne nur, was dem Gespräch hilft. Ein veraltetes Diagramm schadet mehr als keines.

## Euer Projekt im Kurs

- Fangt mit dem kleinsten Stück an, das von vorn bis hinten funktioniert.
- Legt fest, was „fertig“ bedeutet: getestet, kommentiert, zusammengeführt.
- Plant Puffer ein. Schätzungen sind fast immer zu optimistisch.
- Notiert Entscheidungen mit Datum. Für die Dokumentation und das Kolloquium ist das Gold wert.

## Trügerisch

- „Neun Leute schaffen es neunmal so schnell.“ Jede weitere Person erhöht den Abstimmungsaufwand. <!--wrong-->
- „Alle Tests grün, also fehlerfrei.“ Tests zeigen nur, was man geprüft hat. <!--wrong-->
- „Agil heißt ohne Plan.“ Es wird ständig geplant, nur in kleineren Portionen. <!--wrong-->
