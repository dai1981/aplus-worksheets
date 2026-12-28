## Una red de colectivos en una tabla
Hay viajes directos entre Rosario, Paraná y Córdoba, pero no entre todas y no en los dos sentidos. Anotá 1 si existe un viaje de la ciudad de la fila a la de la columna.

| | R | P | C |
| R | 0 | 1 | 1 |
| P | 1 | 0 | 0 |
| C | 0 | 1 | 0 |

Si multiplicás esa matriz por sí misma, cada casilla dice **de cuántas maneras se llega con exactamente un transbordo**. Las matrices no son solo tablas: calculan.

## Multiplicar: fila por columna
Cada fila de la primera se combina con cada columna de la segunda.

::: Presupuesto
? Escuela A compra 3 pelotas y 5 redes; B, 2 y 4. En el negocio 1, pelota 20 y red 30; en el 2, 22 y 27 (en miles).
A, negocio 1: 3 · 20 + 5 · 30 = 210
A, negocio 2: 3 · 22 + 5 · 27 = 201
B: 2 · 20 + 4 · 30 = 160 y 2 · 22 + 4 · 27 = 152
= filas (210, 201) y (160, 152)
:::

Una de 2 × **3** por una de **3** × 4 da 2 × 4: los números de adentro coinciden y desaparecen. Multiplicar casilla con casilla no es el producto de matrices. <!--wrong-->

## Reglas que cambian
| Con números | Con matrices |
| ab = ba | en general, A · B ≠ B · A |
| ab = 0 obliga a que uno sea 0 | puede dar 0 sin que ninguna lo sea |
| (a + b)² = a² + 2ab + b² | A² + AB + BA + B² |

El orden es parte de la operación. Por eso existe «multiplicar por la izquierda».

## Transpuesta e identidad
La transpuesta cambia filas por columnas, y (A · B)ᵗ = Bᵗ · Aᵗ, con el orden invertido. La identidad I tiene unos en la diagonal y no modifica nada.

## La inversa: deshacer
A · A⁻¹ = I. Para una de 2 × 2 con filas (a, b) y (c, d): intercambiá a y d, cambiá el signo de b y c, y dividí todo por ad − bc. Si ad − bc = 0, **no hay inversa**: la matriz aplasta información.

Para tamaños mayores, Gauss-Jordan: escribí A al lado de I y transformá A en I; a la derecha aparece A⁻¹.

## Ecuaciones matriciales
A · X + B = C. Resto B: A · X = C − B. Multiplico por A⁻¹ **a la izquierda**: X = A⁻¹(C − B). Escribir (C − B)A⁻¹ da otra matriz. No existe «dividir por A».

## Potencias con patrón
Con filas (1, 1) y (0, 1): A² tiene (1, 2) y (0, 1); A³, (1, 3) y (0, 1). Se adivina Aⁿ: (1, n) y (0, 1). Después se demuestra por inducción.

## Imágenes que giran
Un dibujo son puntos. Multiplicar cada uno por una matriz lo transforma: (0, −1; 1, 0) gira 90°; (2, 0; 0, 2) duplica; (−1, 0; 0, 1) refleja. Dibujá la letra F con seis puntos. Aplicale las tres. Después aplicá giro y reflexión en los dos órdenes. ¿Cuándo no da lo mismo? Compará con lo que sabés de A · B y B · A. Los motores de videojuegos hacen esto millones de veces por segundo.
