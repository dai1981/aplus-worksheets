## Die Ausleihe im Jugendzentrum

Im Jugendzentrum kann man Bälle, Schläger und Spiele ausleihen. Anfangs reichte ein Zettel an der Wand. Bei 200 Gegenständen und 90 Jugendlichen weiß niemand mehr, wo das zweite Schachspiel ist. Eine Datenbank beantwortet solche Fragen in einem Augenblick, wenn man sie richtig stellt.

| Nr | Gegenstand | Zustand |
| 1 | Schachspiel | gut |
| 2 | Fußball | gut |
| 3 | Schachspiel | defekt |
| 4 | Federball | gut |

Jede Zeile ist ein **Datensatz**, jede Spalte ein **Attribut**. Zwei Schachspiele heißen gleich. Damit man sie unterscheiden kann, gibt es die Nummer. Sie ist der **Primärschlüssel**: für jede Zeile anders und niemals leer.

## Eine Abfrage liest sich fast wie ein Satz

```sql
SELECT Nr, Zustand
FROM Ausleihe
WHERE Gegenstand = 'Schachspiel';
```

Auf Deutsch: Zeig mir Nummer und Zustand aus der Tabelle Ausleihe, und zwar nur von Schachspielen. Als Ergebnis erscheinen die Zeilen 1 und 3 mit zwei Spalten.

- **SELECT** bestimmt die Spalten. Ein Stern heißt: alle.
- **FROM** nennt die Tabelle.
- **WHERE** siebt die Zeilen.
- **ORDER BY** sortiert, mit DESC absteigend.

Die Reihenfolge der Wörter ist vorgeschrieben. Texte stehen in einfachen Anführungszeichen, Zahlen ohne.

## UND, ODER und die Klammer

::: Welche Zeilen kommen?
? Welche Datensätze liefert WHERE Gegenstand = 'Schachspiel' AND Zustand = 'gut'?
Zeile 1: Schachspiel und gut, passt.
Zeile 3: Schachspiel, aber defekt, passt nicht.
Zeilen 2 und 4 sind keine Schachspiele.
= nur Zeile 1
:::

Im Alltag sagt man: „Zeig mir alle Bälle **und** Schachspiele.“ In SQL braucht man dafür OR, denn kein einzelner Gegenstand ist Ball und Schachspiel zugleich. Das ist der häufigste Denkfehler in diesem Thema.

## Zählen und rechnen lassen

`SELECT COUNT(*) FROM Ausleihe WHERE Zustand = 'defekt'` liefert keine Zeilen der Tabelle, sondern eine Zahl, hier 1. Ebenso gibt es SUM, AVG für den Durchschnitt, MIN und MAX. Mit `LIKE 'F%'` findest du alles, was mit F beginnt. Das Prozentzeichen steht für beliebig viele Zeichen.

## Warum nicht einfach eine Kalkulationstabelle?

- Viele Leute können zugleich mit derselben Datenbank arbeiten.
- Sie kann Regeln prüfen, etwa dass keine Nummer doppelt vorkommt.
- Sie kann mehrere Tabellen verbinden, zum Beispiel Gegenstände und Personen.
- Sie bleibt auch bei Millionen Zeilen schnell.

Für die Punktetabelle eurer Spielrunde reicht eine Kalkulation völlig.

## Verändern mit Bedacht

INSERT fügt Zeilen hinzu, UPDATE ändert, DELETE löscht. Vergisst man bei den letzten beiden das WHERE, trifft es **alle** Zeilen. Profis testen die Bedingung deshalb zuerst mit einem harmlosen SELECT.

## Prüf deinen Blick

- „Der Name ist ein guter Primärschlüssel.“ Zwei Kinder können Emma Schmidt heißen. <!--wrong-->
- „SELECT wählt die Zeilen aus.“ Nein, die Spalten. Die Zeilen wählt WHERE. <!--wrong-->
- „WHERE Alter = '13'“ für eine Zahl. Zahlen schreibt man ohne Anführungszeichen. <!--wrong-->

## Denk dir eine Datenbank aus

Wähle ein Thema: Pflanzen auf dem Balkon, Filme der Familie, Haustiere der Klasse. Lege vier Attribute fest, einen Schlüssel und fünf Zeilen. Schreib drei Fragen dazu, einmal auf Deutsch und einmal in SQL. Achte bei echten Personen darauf, nur das zu notieren, was ihr wirklich braucht.
