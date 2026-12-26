## Eine Abfrage von innen nach außen lesen

Geschrieben wird SELECT zuerst, ausgeführt wird es fast zuletzt. Diese gedachte Reihenfolge erklärt die meisten Fehlermeldungen:

!steps FROM und JOIN ; WHERE ; GROUP BY ; HAVING ; SELECT ; ORDER BY | Vom Rohmaterial zum Ergebnis.

Deshalb kann WHERE noch nichts von COUNT wissen: Zu diesem Zeitpunkt gibt es noch keine Gruppen.

## Die Datenbank für diese Seite

Eine Bibliothek arbeitet mit drei Relationen:

> Leser(**LNr**, Name, Ort)
> Buch(**ISBN**, Titel, Jahr)
> leiht(**LNr**, **ISBN**, **Datum**, zurueck)

Der Schlüssel von leiht besteht aus drei Teilen. Nur LNr und ISBN genügten nicht, denn dieselbe Person darf dasselbe Buch später noch einmal ausleihen.

## JOIN verstehen statt auswendig lernen

Stell dir vor, jede Zeile von Leser wird neben **jede** Zeile von leiht gelegt. Bei 100 Lesern und 500 Ausleihen sind das 50 000 Paare. Die ON-Bedingung wirft alle weg, bei denen die LNr nicht übereinstimmt. Es bleiben 500.

Wer noch nie etwas ausgeliehen hat, taucht im Ergebnis nicht auf. Sollen diese Personen erscheinen, nimmt man LEFT JOIN. Die fehlenden Werte sind dann NULL.

```sql
SELECT Leser.Name, COUNT(leiht.ISBN) AS Anzahl
FROM Leser
LEFT JOIN leiht ON Leser.LNr = leiht.LNr
GROUP BY Leser.LNr, Leser.Name
HAVING COUNT(leiht.ISBN) < 3
ORDER BY Anzahl DESC;
```

COUNT(leiht.ISBN) zählt nur vorhandene Werte und liefert für Nichtleser 0. Mit COUNT(*) käme fälschlich 1 heraus, weil die Zeile selbst mitgezählt wird.

## WHERE oder HAVING?

::: Zwei Bedingungen
? Gesucht: Orte mit mehr als 20 Lesern, gezählt nur Personen, deren Name mit A beginnt. Welche Bedingung gehört wohin?
„Name beginnt mit A“ betrifft einzelne Zeilen: WHERE Name LIKE 'A%'.
„mehr als 20“ betrifft die Gruppe: HAVING COUNT(*) > 20.
= eine in WHERE, eine in HAVING
:::

## NULL ist nicht null

NULL bedeutet „unbekannt“. Ein Vergleich mit etwas Unbekanntem ist weder wahr noch falsch. Darum liefert WHERE zurueck = NULL nie eine Zeile. Richtig ist **IS NULL**. Bücher, die noch draußen sind, findest du so:

```sql
SELECT Buch.Titel
FROM Buch JOIN leiht ON Buch.ISBN = leiht.ISBN
WHERE leiht.zurueck IS NULL;
```

## Unterabfragen

Manchmal braucht man erst ein Ergebnis, um danach zu fragen. „Welche Bücher sind älter als der Durchschnitt?“

```sql
SELECT Titel FROM Buch
WHERE Jahr < (SELECT AVG(Jahr) FROM Buch);
```

Die innere Abfrage liefert genau eine Zahl. Liefert sie mehrere Werte, verwendet man IN statt eines Vergleichszeichens.

## Normalisieren mit einer Frage

Geh jede Spalte durch und frage: **Wovon hängt das ab?** Die Antwort muss lauten: vom Schlüssel, vom ganzen Schlüssel und von nichts als dem Schlüssel.

- Stünde Titel in der Relation leiht, hinge er nur von ISBN ab, also nur von einem Teil. Verstoß gegen die 2. Normalform.
- Stünden bei Leser PLZ und Ort, hinge Ort von PLZ ab. Verstoß gegen die 3. Normalform.

## Sicherheit: Eingaben sind keine Befehle

Baut ein Programm SQL durch Zusammenkleben von Texten, kann ein Angreifer in ein Namensfeld ein Stück SQL eintippen und Daten auslesen. Diese **SQL-Injection** verhindert man mit vorbereiteten Anweisungen, bei denen Eingaben nur als Werte behandelt werden.

## Letzter Check vor der Abgabe

- Jede Spalte in SELECT steht entweder in GROUP BY oder in einer Aggregatfunktion.
- Zu jedem JOIN gehört ein ON.
- Gleichnamige Spalten haben den Tabellennamen davor.
