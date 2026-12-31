## Eine Tabelle über Berge
| id | name | hoehe | land |
| 1 | Großglockner | 3798 | Kärnten |
| 2 | Wildspitze | 3768 | Tirol |
| 3 | Dachstein | 2995 | Oberösterreich |
| 4 | Schneeberg | 2076 | Niederösterreich |

Jede Zeile ist ein Datensatz. Die **id** ist der Primärschlüssel: nie doppelt, nie leer. Der Name eignet sich nicht, denn es gibt mehrere Berge, die Schwarzkogel heißen.

## Drei Fragen, drei Wörter
```sql
SELECT name, hoehe
FROM berge
WHERE hoehe > 2500
ORDER BY hoehe DESC
```
**Was** will ich sehen, **woher** kommt es, **welche** Zeilen? Hier drei Berge, der höchste zuerst.

::: Vorhersagen
? SELECT COUNT(*) FROM berge WHERE hoehe < 3000
Dachstein und Schneeberg
= Eine einzige Zahl: 2
:::

| Zeichen | Bedeutung |
| * | alle Spalten |
| LIKE ’S%’ | beginnt mit S |
| AND, OR | wie bei if |
| <> | ungleich |

Text steht in einfachen **Anführungszeichen**, Zahlen nicht.

## Ausprobieren in Python
```py
import sqlite3
d = sqlite3.connect(":memory:")
d.execute("CREATE TABLE berge (name TEXT, hoehe INTEGER)")
d.executemany("INSERT INTO berge VALUES (?, ?)", [("Großglockner", 3798), ("Dachstein", 2995), ("Schneeberg", 2076)])
for zeile in d.execute("SELECT name FROM berge WHERE hoehe < 3000 ORDER BY name"):
    print(zeile[0])
print(d.execute("SELECT AVG(hoehe) FROM berge").fetchone()[0] > 2900)
---
Dachstein
Schneeberg
True
```

## Vorsicht beim Ändern
UPDATE und DELETE ohne WHERE treffen **alle** Zeilen. Profis schreiben zuerst ein SELECT mit derselben Bedingung und schauen, was herauskommt.

## Ein Name wie Gift
Gibt jemand im Suchfeld statt eines Namens SQL-Befehle ein und das Programm klebt sie ungeprüft zusammen, kann er Daten stehlen. Die Fragezeichen oben im Python-Code verhindern diese **SQL-Injection**.

## Wer hat Daten über dich?
Schulverwaltung, Bücherei, Verein, e-card. Jede Datenbank darf nur für ihren Zweck benützt werden. Auf **ELGA** sieht man sogar nach, wer auf die eigenen Gesundheitsdaten zugegriffen hat.

## Eigene Tabelle
Sammelt für 15 Bücher eurer Klassenbibliothek Titel, Jahr, Seiten, Genre. Formuliert fünf Fragen auf Deutsch, tauscht und übersetzt sie in SQL. Welche Frage lässt sich mit dieser Tabelle **nicht** beantworten?
