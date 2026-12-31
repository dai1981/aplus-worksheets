## Vom Text zum Modell
«Ein Verein hat viele Mitglieder. Ein Mitglied kann in mehreren Vereinen sein. Jeder Verein gehört zu einer Gemeinde.»

| Beziehung | Art | Umsetzung |
| Gemeinde – Verein | 1 : n | Fremdschlüssel in Verein |
| Verein – Mitglied | n : m | Tabelle Mitgliedschaft |

Frag bei jeder Beziehung in **beide** Richtungen: Zu einem A gehören wie viele B? Zu einem B wie viele A?

!draw 340 150 ; r 10 20 90 90 L ; r 125 20 90 90 H ; r 240 20 90 90 L ; t 55 38 "Verein" 14 ; t 170 38 "Mitgliedsch." 13 ; t 285 38 "Mitglied" 14 ; t 55 62 "v_id" 13 R ; t 55 82 "name" 13 ; t 55 102 "g_id" 13 B ; t 170 62 "v_id" 13 B ; t 170 82 "m_id" 13 B ; t 170 102 "seit" 13 ; t 285 62 "m_id" 13 R ; t 285 82 "name" 13 ; t 285 102 "ort" 13 ; - 100,65 125,65 K 2 ; - 215,65 240,65 K 2 ; t 170 138 "rot: Primärschlüssel, blau: Fremdschlüssel" 12 | Die mittlere Tabelle löst n : m in zweimal 1 : n auf.

## Warum nicht alles in eine Tabelle?
| Name | Verein | Vereinsort |
| Lea | TV Ried | Ried |
| Jan | TV Ried | Ried |
| Lea | Jodlerklub | Thal |

Zieht der TV um, muss man viele Zeilen ändern und vergisst eine: **Änderungsanomalie**. Tritt das letzte Mitglied aus, verschwindet der ganze Verein: Löschanomalie.

1. Normalform: in jeder Zelle nur ein Wert.
2. Normalform: nichts hängt nur von einem **Teil** des Schlüssels ab.
3. Normalform: nichts hängt von einem Nicht-Schlüssel ab.

::: Welche Form ist verletzt?
? Tabelle Schüler (s_id, name, plz, ortschaft). Schlüssel s_id.
plz bestimmt (vereinfacht) die Ortschaft.
plz ist kein Schlüssel.
= die dritte. Eigene Tabelle PLZ–Ortschaft anlegen.
:::

Achtung, echte Schweiz: Zu einer Postleitzahl gehören manchmal mehrere Orte. Dein Modell muss zur **Wirklichkeit** passen, nicht zum Schulbeispiel.

## Verbinden mit JOIN
```sql
SELECT Mitglied.name, Verein.name
FROM Mitglied
JOIN Mitgliedschaft ON Mitglied.m_id = Mitgliedschaft.m_id
JOIN Verein ON Verein.v_id = Mitgliedschaft.v_id
WHERE Mitglied.ort = 'Thal';
```
Vergisst man die ON-Bedingung, entsteht jede Kombination: Bei 200 Mitgliedern und 30 Vereinen wären das 6’000 Zeilen Unsinn.

## Referenzielle Integrität
Ein Fremdschlüssel darf nur auf etwas zeigen, was es gibt. Beim Löschen eines Vereins muss man entscheiden: verbieten, mitlöschen oder auf NULL setzen. Bei Spitaldaten wäre **Mitlöschen** eine Katastrophe.

## Fallstudie Bibliothek
Entwerft ein Modell für die Schulbibliothek: Buch, Exemplar, Autorin, Ausleihe, Person. Tipp: Ein Titel kann viermal im Regal stehen. Begründet, warum das Rückgabedatum in die **Ausleihe** gehört. Schreibt drei Abfragen: überfällige Bücher, beliebteste Autorin, nie ausgeliehene Titel. Überlegt zum Schluss nach dem Datenschutzgesetz, wie lange ihr speichern dürft, wer was gelesen hat.
