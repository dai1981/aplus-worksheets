## Bisagras de una puerta
Dos varillas de 3 y 4 unidas por un extremo. Ábrelas a 90°: la distancia entre puntas es 5. Ciérralas un poco: menos de 5. Ábrelas más: más de 5. Conjetura:

- Ángulo menor de 90° → c² < a² + b²
- 90° → c² = a² + b²
- Mayor de 90° → c² > a² + b²

La ley de cosenos dice **exactamente cuánto** hay que corregir: c² = a² + b² − 2ab cos C. Si C = 90°, cos C = 0 y la corrección desaparece. Si C es obtuso, el coseno es negativo y la “resta” aumenta.

| C | 0° | 60° | 90° | 120° | 180° |
| c | 1 | √13 | 5 | √37 | 7 |

En los extremos, 4 − 3 y 4 + 3: las varillas quedaron encimadas o en línea.

## De dónde sale
Traza la altura h desde B sobre el lado b. Corta un pedazo a cos C; queda b − a cos C.
- h² = a² − (a cos C)²
- c² = h² + (b − a cos C)² = a² − a²cos²C + b² − 2ab cos C + a²cos²C

Los términos con cos²C se cancelan. Listo.

## Ley de senos con dos alturas iguales
La misma altura h se puede escribir como b sen A y como a sen B. Entonces b sen A = a sen B, o sea {a//sen A} = {b//sen B}. A lado mayor, ángulo mayor.

Un regalo: ese cociente es el **diámetro** del círculo que pasa por los tres vértices.

## ¿Cuál uso?
| Conoces | Ley |
| dos lados y el ángulo entre ellos | cosenos |
| tres lados | cosenos |
| dos ángulos y un lado | senos |
| dos lados y un ángulo que **no** está entre ellos | senos, con cuidado |

::: Caso ambiguo
? A = 30°, a = 6, b = 10. ¿Cuánto mide B?
sen B = 10 × sen 30° ÷ 6 = 0.833.
La calculadora dice 56.4°. Pero 180° − 56.4° = 123.6° tiene el mismo seno.
30° + 123.6° = 153.6°: todavía cabe un tercer ángulo.
= Dos triángulos posibles
:::

La ley de cosenos no tiene ese problema: el coseno sí distingue agudos de obtusos.

## Círculo unitario: ángulos para todos
En un triángulo rectángulo no cabe un ángulo de 200°. En el círculo de radio 1, sí. Gira 200° desde la derecha: el punto queda abajo a la izquierda, (cos 200°, sen 200°) ≈ (−0.94, −0.34).

| Cuadrante | sen | cos | tan |
| I | + | + | + |
| II | + | − | − |
| III | − | − | + |
| IV | − | + | − |

Ángulos sobre los ejes: cos 0° = 1, sen 90° = 1, cos 180° = −1, sen 270° = −1. La tangente de 90° no existe: divide entre 0.

Todo se reduce al primer cuadrante: sen 200° = −sen 20°.

## Dos lanchas
Salen del mismo muelle a 40° una de otra; recorren 12 y 9 km. Distancia: d² = 144 + 81 − 216 × 0.766 ≈ 59.5 → 7.7 km. Restar 12 − 9 = 3 sería ignorar el ángulo.

## Terreno sin escuadras
Marquen con estacas un triángulo grande en el patio. Midan tres lados y calculen los tres ángulos con la ley de cosenos. Verifiquen con transportador y con la suma de 180°. Luego usen área = {1/2}ab sen C y compárenla con la fórmula de Herón. ¿En cuánto difieren? Expliquen de dónde viene la diferencia: ¿de la fórmula o de la cinta?
