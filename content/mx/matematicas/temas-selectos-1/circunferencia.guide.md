## Un sismo, tres estaciones
Cuando tiembla, una estación sismológica puede saber a qué **distancia** ocurrió, por el retraso entre las ondas P y S, pero no en qué dirección. Traza un círculo. Con dos estaciones, dos círculos y hasta dos cruces. Con la tercera queda un solo punto: el epicentro. El GPS usa una idea hermana.

!draw 300 200 ; c G 2 "M13.84 75A76.16 76.16 0 1 1 166.158 75A76.16 76.16 0 1 1 13.8423 75" ; c O 2 "M149.81 70A65.19 65.19 0 1 1 280.192 70A65.19 65.19 0 1 1 149.808 70" ; c B 2 "M103.90 150A46.10 46.10 0 1 1 196.098 150A46.10 46.10 0 1 1 103.902 150" ; o 90 75 4 G ; o 215 70 4 O ; o 150 150 4 B ; o 160 105 6 R | Tres distancias señalan un solo lugar

## Por qué la ecuación tiene cuadrados
“(x, y) está a r unidades de (h, k)” es Pitágoras: (x − h)² + (y − k)² = r². Los signos aparecen cambiados: (x + 4)² es x − (−4), centro en −4.

No es función: a una x le tocan dos y. Para graficarla en una calculadora usa dos mitades: y = k ± √(r² − (x − h)²).

## Completar el cuadrado, con dibujo
x² − 6x: parte el 6 a la mitad y te falta un cuadrito de 3 × 3 = 9 para formar (x − 3)². Si agregas 9 de un lado, agrégalo del otro.

::: ¿Siempre es una circunferencia?
? x² + y² − 4x + 2y + 9 = 0
(x − 2)² + (y + 1)² = −9 + 4 + 1.
= −4: ningún punto cumple; no hay curva
:::

Si el lado derecho sale 0, es un **punto**. Así que x² + y² + Dx + Ey + F = 0 no garantiza nada hasta completar cuadrados. Eso sí: los coeficientes de x² y y² deben ser iguales. Si son 2 y 2, divide primero.

## Centro por tres puntos
A(0, 0), B(6, 0), C(0, 8). El centro equidista: está en x = 3 (mediatriz de AB) y en y = 4 (mediatriz de AC). Centro (3, 4), r = 5. BC mide 10 = diámetro: porque el ángulo en A es recto. Es el **teorema de Tales** en coordenadas.

En el caso general sustituye los tres puntos en la forma con D, E y F: un sistema 3 × 3.

## Recta y circunferencia
Compara la distancia del centro a la recta, d, con r:
| d < r | dos cruces |
| d = r | tangente |
| d > r | no se tocan |

d = {|Ah + Bk + C|//√(A² + B²)}. La recta 3x + 4y = 25 y x² + y² = 25: d = 25 ÷ 5 = 5. Tangente. ¿Dónde? En la dirección (3, 4): el punto (3, 4).

La tangente es perpendicular al radio: su pendiente, −{3/4}; la del radio, {4/3}.

## Alcance de una señal
Antena en (2, 5) con alcance de 10 km. ¿Llega a (9, 12)? 49 + 49 = 98, menor que 100: sí, apenas. Compara cuadrados: no necesitas raíz.

## Cuidado
- r² = 20 → r = 2√5, no 10.
- Diámetro 12 → r² = 36, no 144.
- Sumar 9 y olvidarlo a la derecha cambia el radio.

## Encuentra el epicentro
En un mapa de su estado marquen tres poblaciones. Una persona elige en secreto un punto y da solo las tres distancias (con la escala). Con compás, las demás lo localizan. Repitan con ecuaciones: pongan ejes, escriban las tres circunferencias, réstenlas por parejas (¡los cuadrados desaparecen!) y resuelvan un sistema **lineal**. Luego alteren una distancia en 5 %: ¿los círculos aún coinciden? ¿Cómo reportarían la zona probable?
