## Eine Tabelle, die Ärger macht

Der Musikverein speichert alles in einer einzigen Tabelle:

| Kind | Instrument | Lehrer und Raum |
| Ida | Geige | Frau Kurz, R12 |
| Tim | Geige | Frau Kurz, R12 |
| Ida | Klavier | Herr Demir, R3 |

Frau Kurz zieht in Raum 15 um. Jemand ändert nur Idas Zeile, und schon behauptet die Tabelle zwei verschiedene Dinge. Das ist eine **Änderungsanomalie**. Hört Tim auf und auch Ida mit der Geige, verschwindet Frau Kurz samt Raum ganz: eine **Löschanomalie**. Und eine neue Lehrerin ohne Schüler lässt sich gar nicht eintragen: die **Einfügeanomalie**.

Alle drei haben eine Ursache: Dieselbe Tatsache steht mehrfach da.

## Erst zeichnen, dann Tabellen

1. Entitätstypen suchen: Kind, Lehrkraft, Raum.
2. Attribute dazuschreiben und jeweils einen Schlüssel festlegen.
3. Beziehungen benennen: Kind **hat Unterricht bei** Lehrkraft.
4. Kardinalität in **beide** Richtungen erfragen.

Der vierte Schritt ist der wichtigste. Stell immer zwei Fragen. „Kann ein Kind mehrere Lehrkräfte haben?“ Ja, Ida hat zwei. „Kann eine Lehrkraft mehrere Kinder haben?“ Ja. Also n:m.

## Vom Diagramm zur Tabelle

- **1:n**: Der Fremdschlüssel kommt auf die n-Seite. Eine Klasse hat viele Kinder, also steht die KlassenNr beim Kind.
- **n:m**: Es entsteht eine neue Tabelle mit beiden Schlüsseln.
- **1:1**: Der Fremdschlüssel darf auf eine der beiden Seiten.

::: Umsetzen
? Setze Kind und Lehrkraft mit der n:m-Beziehung „Unterricht“ um. Der Unterricht hat außerdem einen Wochentag.
Kind(KNr, Name)
Lehrkraft(LNr, Name, Raum)
Unterricht(KNr, LNr, Tag)
= drei Tabellen, der Wochentag gehört zur Beziehung
:::

Warum steht der Tag nicht beim Kind? Weil Ida montags Geige und donnerstags Klavier hat. Er hängt von **beiden** ab.

Zieht Frau Kurz jetzt um, ändert man genau eine Zelle.

## Wieder zusammenfügen

Getrennte Tabellen sind sauber, aber schlecht zu lesen. Mit JOIN werden sie für eine Abfrage kurz vereint:

```sql
SELECT Kind.Name, Lehrkraft.Raum
FROM Kind
JOIN Unterricht ON Kind.KNr = Unterricht.KNr
JOIN Lehrkraft ON Unterricht.LNr = Lehrkraft.LNr
WHERE Unterricht.Tag = 'Montag';
```

Lies die ON-Zeilen als „gehört zu“. Bei zwei JOINs wandert man von Tabelle zu Tabelle über die Schlüssel wie über Trittsteine.

## Die Normalformen in Alltagssprache

- **1. Normalform**: In jeder Zelle steht nur ein Wert. „Geige, Klavier“ in einem Feld ist verboten.
- **2. Normalform**: Jedes Attribut hängt vom **ganzen** Schlüssel ab und nicht nur von einem Teil.
- **3. Normalform**: Kein Attribut hängt von einem anderen Nicht-Schlüssel-Attribut ab. Postleitzahl und Ort sind das Standardbeispiel.

Wie weit ihr das behandelt, ist je nach Bundesland und Schulform verschieden.

## Entwurfsfehler

- Den Fremdschlüssel bei 1:n auf die 1-Seite setzen. Dann müsste die Klasse in einem Feld 28 Kinder aufzählen. <!--wrong-->
- Alter statt Geburtsdatum speichern. Nach einem Jahr stimmt es nicht mehr. Was man berechnen kann, speichert man nicht. <!--wrong-->
- Eine n:m-Beziehung mit Spalten wie Kurs1, Kurs2, Kurs3 lösen. Beim vierten Kurs ist Schluss. <!--wrong-->

## Üben am Beispiel Kino

Filme, Säle, Vorstellungen, Sitzplätze, Buchungen. Welche Kardinalität besteht zwischen Film und Saal? Warum ist „Vorstellung“ mehr als eine bloße Verbindung? Tipp: Sie hat eine eigene Uhrzeit und einen eigenen Preis.
