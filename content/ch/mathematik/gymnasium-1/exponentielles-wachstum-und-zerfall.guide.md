## Vom Prozentsatz zum Faktor
Plus 4 % heisst mal 1.04, minus 4 % mal 0.96. Nach n Schritten N(n) = N₀ · qⁿ. Willst du von Jahren auf Monate wechseln, brauchst du die zwölfte **Wurzel**, nicht ein Zwölftel: 1.04 hoch {1/12} ≈ 1.00327.

## Halbwertszeit
Nach jeder Halbwertszeit T bleibt die Hälfte: N(t) = N₀ · 0.5 hoch {t/T}. Nach zehn Halbwertszeiten ist weniger als ein Tausendstel übrig, denn 2¹⁰ = 1’024.
!fn 0 6 0 100 1 20 100*0.5^x A,1,50 B,2,25 C,3,12.5 | Pro Schritt halbiert sich der Bestand.

| Stoff | Halbwertszeit |
| Koffein im Körper | rund 5 Stunden |
| Iod-131 | 8 Tage |
| Cäsium-137 | 30 Jahre |
| Kohlenstoff-14 | 5’730 Jahre |

::: Pfahlbauer am Zürichsee
? Ein Holzpfahl enthält noch 58 % des ursprünglichen Kohlenstoffs-14. Wie alt ist er ungefähr?
0.5 hoch (t : 5’730) = 0.58
t = 5’730 · lg 0.58 : lg 0.5
≈ 5’730 · 0.786 ≈ 4’500
= rund 4’500 Jahre
:::

Die Pfahlbauten rund um die Alpen sind UNESCO-Welterbe. Genauer als mit Kohlenstoff datiert man Holz dort mit den **Jahrringen**, manchmal auf das Jahr genau.

## Cäsium im Tessin
Nach dem Unfall von Tschernobyl 1986 regnete es im Tessin und in Teilen der Ostschweiz stark. Darum findet man dort bis heute Cäsium-137, zum Beispiel in Wildschweinen. 2026, nach 40 Jahren, sind davon noch 0.5 hoch ({40/30}) ≈ 40 % da. Der Rest ist zerfallen, ein Teil auch ausgewaschen.

## Rückwärts rechnen
Nach 3 Jahren mit je 8 % Verlust ist ein Auto noch 23’361 Fr. wert. Neuwert: 23’361 : 0.92³ = 30’000 Fr. Teilen, nicht 24 % dazuschlagen.

## Grenzen des Modells
Bakterien verdoppeln sich vielleicht alle 20 Minuten. Nach zwei Tagen wären es 2¹⁴⁴, schwerer als die Erde. Vorher gehen Platz und Nahrung aus. Das Wachstum flacht dann ab (**logistisch**). Schreib zu jedem Modell dazu, wie lange es wohl gilt.

## Experiment Bierschaum oder Süssmost
Miss bei frisch eingeschenktem Süssmost mit Schaum (oder alkoholfreiem Bier) alle 15 Sekunden die Schaumhöhe. Bilde Quotienten. Sind sie ungefähr gleich, liegt exponentieller Zerfall vor. Bestimme daraus die Halbwertszeit und vergleicht verschiedene Getränke.
