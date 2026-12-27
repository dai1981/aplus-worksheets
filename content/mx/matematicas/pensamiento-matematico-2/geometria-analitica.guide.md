## Un mapa vuelve números a la geometría
René Descartes y Pierre de Fermat, en el siglo XVII, tuvieron la misma idea: si cada punto es una pareja de números, una figura se puede **calcular**. ¿Son perpendiculares? ¿Está alineado? Ya no hay que confiar en el dibujo.

## La distancia es Pitágoras acostado
A(1, 2), B(5, 5). Avanza 4 y sube 3: hipotenusa 5.

!draw 260 170 ; - 30,150 240,150 K 2 ; - 30,150 30,10 K 2 ; - 60,95 190,95 O 3 ; - 190,95 190,25 O 3 ; - 60,95 190,25 G 4 ; o 60 95 5 K ; o 190 25 5 K ; t 58 118 "A(1, 2)" 13 K ; t 196 16 "B(5, 5)" 13 K ; t 125 113 "4" 14 O ; t 203 64 "3" 14 O ; t 115 50 "5" 15 G | Los catetos son las diferencias de coordenadas

El cuadrado borra el signo: da lo mismo A − B que B − A, mientras no mezcles.

## Clasificar sin transportador
Triángulo P(0, 0), Q(4, 2), R(1, 8).
- PQ² = 16 + 4 = 20
- QR² = 9 + 36 = 45
- PR² = 1 + 64 = 65

20 + 45 = 65: recto en **Q**. Trabaja con los cuadrados y ahórrate las raíces.

## Punto medio: el promedio
Si M(3, 1) es el punto medio de A(−1, 4) y B, ¿dónde está B? De A a M: +4 y −3. Da el mismo salto: B(7, −2).

::: Área con coordenadas
? A(1, 1), B(7, 2), C(4, 6)
Rodea con un rectángulo de 6 × 5 = 30.
Quita tres triángulos: 6 × 1 ÷ 2 = 3; 3 × 4 ÷ 2 = 6; 3 × 5 ÷ 2 = 7.5.
30 − 16.5.
= 13.5 unidades cuadradas
:::

## La agujeta
Para más vértices, escribe las coordenadas en columna, repite la primera y multiplica en cruz.

| x | y | baja | sube |
| 1 | 1 | 1 × 2 = 2 | 1 × 7 = 7 |
| 7 | 2 | 7 × 6 = 42 | 2 × 4 = 8 |
| 4 | 6 | 4 × 1 = 4 | 6 × 1 = 6 |
| 1 | 1 | | |

Baja: 48. Sube: 21. (48 − 21) ÷ 2 = 13.5. Igual. Recorre los vértices **en orden**, sin cruzar. Si el resultado es 0, los puntos están alineados.

## Dos maneras de demostrar
*Las diagonales de un rectángulo son iguales.*

**Sintética**: los triángulos formados por dos lados y una diagonal son congruentes por LAL.

**Analítica**: vértices (0, 0), (a, 0), (a, b), (0, b). Una diagonal: √(a² + b²). La otra: √((a − 0)² + (0 − b)²) = √(a² + b²).

La primera explica con ideas; la segunda es casi automática si **eliges bien los ejes**. Poner una esquina en el origen ahorra la mitad del trabajo. Usa letras: con números solo probarías un caso.

## Lugar geométrico
¿Qué puntos (x, y) están a 5 del origen? √(x² + y²) = 5, es decir, x² + y² = 25: una circunferencia. ¿Y los que equidistan de A y B? La mediatriz. Una condición se vuelve ecuación.

## GPS: tres distancias
Un satélite que está a cierta distancia te coloca en un círculo (en el plano). Dos: dos puntos. Tres: uno solo. El sistema real trabaja en el espacio, con esferas y al menos cuatro satélites, porque también corrige el reloj.

## El centro de tu municipio
En una impresión de mapa coloca ejes y elige unidades según la escala. Ubica escuela, clínica, mercado y terminal. Calcula: las seis distancias en línea recta, el área del polígono con la agujeta y el punto promedio de los cuatro. ¿Sería buen lugar para un centro cultural? Compara con la distancia por calles. Verifica después en GeoGebra y anota de dónde salen las diferencias.
