## Un número que mide aplastamiento
Una matriz de 2 × 2 transforma el cuadrado de lado 1 en un paralelogramo. ¿Con qué área? Exactamente **|ad − bc|**. Con filas (3, 1) y (1, 2), área 5: todo se agranda 5 veces. Con (2, 4) y (1, 2), el determinante es 0: el cuadrado se aplasta en un segmento. Y lo aplastado no se puede recuperar. Por eso, *determinante cero significa sin inversa*.

!draw 320 170 ; > 30,150 300,150 K ; > 60,165 60,10 K ; r 60 120 30 30 G ; p O 60,150 150,120 180,60 90,90 ; t 75 140 "1" 13 W ; t 120 110 "5" 18 K | El cuadrado unidad se transforma en un paralelogramo de área 5

## Tres por tres: Sarrus
Copiá las dos primeras columnas a la derecha. Sumá los productos de las tres diagonales que bajan y restá los de las tres que suben. Solo sirve para **3 × 3**. En 4 × 4 no funciona. <!--wrong-->

## Desarrollar por una línea
Elegí la fila o columna con más ceros. Cada elemento se multiplica por el determinante que queda al tachar su fila y su columna, con el signo del tablero de ajedrez: + − +, − + −, + − +.

::: Con dos ceros, un solo cálculo
? Filas (2, 0, 0), (5, 3, 1), (7, 4, 2).
Desarrollo por la primera fila: solo cuenta el 2.
2 · (3 · 2 − 1 · 4)
= 4
:::

## Propiedades para trabajar menos
| Si… | El determinante… |
| intercambio dos filas | cambia de signo |
| multiplico una fila por k | se multiplica por k |
| multiplico toda la matriz por k | se multiplica por kⁿ |
| sumo a una fila un múltiplo de otra | no cambia |
| dos filas son proporcionales | es 0 |

|2A| con A de 3 × 3 y |A| = 5: 2³ · 5 = **40**, no 10. Cada una de las tres filas aportó un 2.

Con la cuarta propiedad se fabrican ceros. En una matriz triangular, el determinante es el producto de la diagonal.

## Sin calcular
|A| = 3 y |B| = −2, de orden 3. |A · B| = −6. |A⁻¹| = {1/3}. |Aᵗ| = 3. |A²| = 9. En cambio, |A + B| **no** se puede saber.

## Un parámetro
¿Para qué k no tiene inversa la matriz de filas (k, 4) y (1, k)? k² − 4 = 0: k = 2 y k = −2. Para todos los demás valores sí.

## Rango
Es la cantidad de filas que aportan información nueva. Filas (1, 2, 3), (2, 4, 6), (0, 1, 1): la segunda es el doble de la primera. Rango 2. Con un menor distinto de 0 de orden 2 alcanza para probarlo, si el de orden 3 es 0.

## Área de un barrio
Vértices de un polígono en orden: (0; 0), (6; 1), (8; 5), (3; 7). La *fórmula del agrimensor* suma x₁y₂ − x₂y₁ de cada par de vecinos y divide por 2. Son pequeños determinantes. Calculalo: (0 + 22 + 41 + 0) : 2 = 31,5. Ahora elegí un predio real en un mapa con cuadrícula, anotá sus vértices y hallá su superficie. Si recorrés los puntos en el otro sentido, ¿qué cambia?
