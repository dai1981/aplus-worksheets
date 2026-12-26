## Eine Funktion, die nur zählt
Eine Folge ordnet jeder Nummer n = 1, 2, 3, … eine Zahl zu. a₅ heißt „fünftes Glied“. Zwischen a₁ und a₂ liegt nichts, der Graph besteht aus einzelnen Punkten.

Zwei Typen sind besonders wichtig, und du kennst beide längst unter anderem Namen: Die **arithmetische** Folge wächst linear, die **geometrische** exponentiell.

| | arithmetisch | geometrisch |
| Von Glied zu Glied | + d | · q |
| Prüfen | Differenz konstant | Quotient konstant |
| Formel | a₁ + (n − 1) · d | a₁ · q^(n − 1) |

## Warum n − 1?
Vom ersten zum zehnten Glied sind es nur **neun** Schritte, so wie zwischen zehn Zaunpfählen neun Felder liegen. Der Fehler um eins ist der häufigste bei Folgen.

::: Zwei Glieder gegeben
? Arithmetische Folge mit a₃ = 11 und a₈ = 31. Wie heißt a₂₀?
Von 3 bis 8 sind es 5 Schritte: 20 : 5 = 4, also d = 4
a₁ = 11 − 2 · 4 = 3
a₂₀ = 3 + 19 · 4
= 79
:::

Geometrisch teilst du statt zu subtrahieren: a₂ = 6, a₅ = 48. In drei Schritten Faktor 8, also q = 2 und a₁ = 3. Bei einer **geraden** Schrittzahl kommen zwei q infrage, eines positiv, eines negativ.

## Rekursiv oder explizit?
**Rekursiv** sagt, wie es weitergeht: a₁ = 3, a_(n + 1) = a_n + 4. **Explizit** springt direkt zum Ziel: a_n = 4n − 1. Computer lieben Rekursion, für a₁₀₀₀ willst du die explizite Form.

Manche Folgen lassen sich fast nur rekursiv angeben. Bei der Fibonacci-Folge 1, 1, 2, 3, 5, 8, … ist jedes Glied die Summe der beiden davor.

## Der Name verrät etwas
In einer arithmetischen Folge ist jedes Glied das **arithmetische Mittel** seiner Nachbarn: 7 liegt genau zwischen 3 und 11. In einer geometrischen ist es das geometrische Mittel: 6 zwischen 3 und 12, denn √(3 · 12) = 6.

## Beide in einer Aufgabe
Angebot A: 2000 € Gehalt, jedes Jahr 80 € mehr. Angebot B: 1900 €, jedes Jahr 4 % mehr. Im 10. Jahr: A 2720 €, B 1900 · 1,04⁹ ≈ 2704 €. Im 11. Jahr hat B überholt. Exponentielles Wachstum gewinnt immer, die Frage ist nur wann.

## Töne sind geometrisch
Auf dem Klavier verdoppelt sich die Frequenz mit jeder Oktave, und dazwischen liegen zwölf gleiche Schritte. Berechnet q aus q¹² = 2. Bestimmt vom Kammerton 440 Hz aus die Frequenzen der nächsten zwölf Töne. Prüft drei davon mit einer Stimmgeräte-App. Warum rücken die Bünde auf einem Gitarrenhals immer enger zusammen? Messt nach, ob ihre Abstände eine geometrische Folge bilden.
