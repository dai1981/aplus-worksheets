## Der Fahrplan
!flow Skizze ; Zielfunktion ; Nebenbedingung_einsetzen ; ableiten_und_prüfen | Vier Stationen bei jeder Extremwertaufgabe
Die Zielfunktion ist das, was **möglichst groß oder klein** werden soll. Die Nebenbedingung ist das, was fix ist: die Zaunlänge, das Volumen, das Budget.

::: Gehege am Stadl
? 40 m Zaun, eine Seite ist die Stadlwand. Wie wird die Fläche am größten?
A = x · y mit 2x + y = 40
A(x) = x · (40 − 2x) = 40x − 2x²
A′(x) = 40 − 4x = 0, also x = 10
y = 20
= 200 m²
:::
Ohne Wand käme ein Quadrat mit 10 m Seite und nur 100 m² heraus. Die Wand verdoppelt die Fläche.

## Randwerte nicht vergessen
Welche x sind überhaupt möglich? Hier 0 bis 20. Am Rand ist die Fläche null, also ist die Stelle im Inneren wirklich das Maximum. Manchmal liegt der beste Wert aber **am Rand**, etwa wenn eine Kiste höchstens 8 cm hoch sein darf und die Rechnung 11 liefert.

## Schachtel aus Karton
Aus 30 cm mal 30 cm werden an den Ecken Quadrate mit Seite x ausgeschnitten. V(x) = x · (30 − 2x)². V′(x) = (30 − 2x)(30 − 6x). Nullstellen 15 und 5. Bei 15 bleibt nichts übrig, also x = 5 und V = 2000 cm³.

| x in cm | 3 | 5 | 7 |
| V in cm³ | 1728 | 2000 | 1792 |

Die Tabelle bestätigt es ohne zweite Ableitung.

## Dose mit wenig Blech
Bei festem Volumen ist die Zylinderoberfläche am kleinsten, wenn die Höhe gleich dem Durchmesser ist. Miss Dosen in eurer Speis nach. Viele sind höher, weil auch Griffigkeit, Verschnitt und Regalplatz zählen. Das mathematische Optimum ist nur für die **gestellte** Frage optimal.

## Tipp mit Wurzeln
Ist ein Abstand d = √(…) zu minimieren, untersuch gleich d². Es wird an derselben Stelle klein, und du sparst dir die Wurzel beim Ableiten. Probier es: Welcher Punkt auf y = x² liegt am nächsten bei (0|2)? Überleg zuerst an der Skizze, wie viele Lösungen zu erwarten sind.
