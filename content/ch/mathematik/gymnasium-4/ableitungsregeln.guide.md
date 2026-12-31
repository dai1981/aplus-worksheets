## Welche Regel?
Frag: Was würde ich beim Einsetzen einer Zahl **zuletzt** rechnen?

| zuletzt | Regel |
| plus oder minus | einzeln ableiten |
| mal | Produktregel |
| durch | Quotientenregel |
| Klammer hoch, sin(…), e hoch … | Kettenregel |

## Kette: aussen mal innen
(3x² + 1)⁵: aussen hoch 5, innen 3x² + 1. Ableitung 5 · (3x² + 1)⁴ · 6x. Die innere Ableitung vergisst man leicht. Denk an Zahnräder: Dreht das kleine 3-mal so schnell wie das grosse und das nächste 2-mal so schnell wie das kleine, ist die gesamte Übersetzung 6. Änderungsraten **multiplizieren** sich.

## Warum die Produktregel zwei Summanden hat
Ein Rechteck mit den Seiten u und v wächst. Die Fläche nimmt oben um u · Δv zu und rechts um v · Δu. Das winzige Eckstück Δu · Δv fällt im Grenzwert weg. Also (uv)′ = u′v + uv′. Und **nicht** u′ · v′: Mit u = v = x wäre das 1 statt 2x.

::: Drei auf einmal
? Leite f(x) = x² · e³ˣ ab und vereinfache.
u = x², u′ = 2x
v = e³ˣ, v′ = 3 · e³ˣ
2x · e³ˣ + 3x² · e³ˣ
= x · (2 + 3x) · e³ˣ
:::

Ausklammern lohnt sich, denn so siehst du die Nullstellen von f′ sofort.

## Quotient durch Umschreiben sparen
{5//x³} ist 5x⁻³, Ableitung −15x⁻⁴. Und (x² + 3x) : x ist x + 3. Schau **vor** dem Ableiten, ob es einfacher geht. Die Quotientenregel brauchst du nur, wenn wirklich zwei Funktionen übrig bleiben.

## e ist seine eigene Ableitung
Bei 2ˣ ist die Ableitung 2ˣ · ln 2, bei 3ˣ ist sie 3ˣ · ln 3. Es gibt genau eine Basis, bei der der Faktor 1 ist. Das ist e. Darum wimmelt es in Physik und Biologie von eˣ: «Die Änderung ist so gross wie der Bestand».

## ln x aus der Umkehrung
Aus e hoch ln x = x folgt mit der Kettenregel e hoch ln x mal (ln x)′ = 1. Also (ln x)′ = {1/x}. Ein Beweis in einer Zeile. Mach dasselbe mit (√x)² = x und finde (√x)′.

## Typische Prüfungsfehler
- (sin 2x)′ = cos 2x. Es fehlt mal 2.
- (e²)′ = e². Falsch, e² ist eine Zahl. Ableitung 0.
- (ln 5x)′ = {1//5x}. Kettenregel: {1//5x} · 5 = {1/x}.
- Beim Quotienten u und v vertauscht. Merke: **zuerst** wird der Zähler abgeleitet.

Erfinde zu jeder Regel eine Aufgabe, lass sie von einem Algebraprogramm lösen und erkläre, falls das Resultat anders aussieht, warum es trotzdem gleich ist.
