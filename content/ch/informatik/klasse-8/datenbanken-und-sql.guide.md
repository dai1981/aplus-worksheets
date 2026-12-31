## Eine Tabelle mit Gipfeln
| Id | Name | Hoehe | Kanton |
| 1 | Säntis | 2502 | AI |
| 2 | Piz Bernina | 4048 | GR |
| 3 | Dom | 4546 | VS |
| 4 | Weisshorn | 4505 | VS |

```sql
SELECT Name, Hoehe
FROM Gipfel
WHERE Kanton = 'VS'
ORDER BY Hoehe DESC;
```
Ergebnis: Dom 4546, dann Weisshorn 4505. Lies es wie einen Satz: **Zeige** Name und Höhe **aus** Gipfel, **wo** der Kanton VS ist, **sortiert** nach Höhe absteigend.

::: Welche Zeilen?
? WHERE Hoehe > 4000 AND Kanton = ’GR’
über 4000: Piz Bernina, Dom, Weisshorn
davon GR: Piz Bernina
= eine Zeile
:::

Mit OR statt AND wären es drei. Text steht in einfachen Anführungszeichen, Zahlen nicht.

## Warum eine Id?
Es gibt in der Schweiz mehrere Schwarzhörner. Der Name reicht nicht, um eines eindeutig zu bestimmen. Der **Primärschlüssel** ist immer eindeutig und ändert sich nie. Bei Menschen in der Schweiz ist es oft die AHV-Nummer.

## Tabelle oder Datenbank?
| Tabellenkalkulation | Datenbank |
| rechnen, Diagramme | viele Daten, viele Leute gleichzeitig |
| jeder kann alles ändern | Rechte pro Benutzer |
| Zelle anklicken | Abfrage schreiben |

## Zählen und Mitteln
```sql
SELECT Kanton, COUNT(*), AVG(Hoehe)
FROM Gipfel
GROUP BY Kanton;
```
VS hat 2 Gipfel mit Mittelwert (4546 + 4505) : 2 = 4525.5. Ohne GROUP BY gäbe es nur eine einzige Zahl für alle.

## Vorsicht mit DELETE
DELETE FROM Gipfel; ohne WHERE löscht **alles**. Profis schreiben zuerst ein SELECT mit derselben Bedingung und schauen, was betroffen wäre. Dann erst wird gelöscht.

## Eingeschleuste Befehle
Tippt jemand ins Suchfeld ’ OR ’1’=’1, kann ein schlecht gebautes Programm die ganze Tabelle zeigen. Das heisst SQL-Injection. Gegenmittel: Eingaben **nie** direkt in den Befehl kleben, sondern als Parameter übergeben.

## Offene Daten nutzen
Auf opendata.swiss veröffentlichen Bund, Kantone und Gemeinden Tausende Datensätze: Haltestellen, Wetter, Baumkataster, Geburten. Ladet einen als CSV herunter, importiert ihn in ein Datenbankprogramm und beantwortet drei eigene Fragen mit SQL. Schreibt zu jeder Frage die Abfrage, die Zahl der Treffer und einen Satz, was das Ergebnis **nicht** aussagt.
