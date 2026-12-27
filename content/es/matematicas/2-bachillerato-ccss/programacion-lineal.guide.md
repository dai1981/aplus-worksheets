## Decidir con límites
Nadie tiene tiempo, dinero ni espacio infinitos. La programación lineal elige **lo mejor dentro de lo posible**. Nació en los años cuarenta para organizar suministros y hoy planifica rutas de reparto, turnos de hospital y mezclas de piensos.

## Una receta de siete pasos
1. Defino x e y **con palabras**.
2. Hago una tabla con los recursos.
3. Escribo las restricciones, incluidas x ≥ 0 e y ≥ 0.
4. Escribo la función objetivo F(x, y).
5. Dibujo las rectas y sombreo la región.
6. Calculo los vértices.
7. Evalúo F y contesto con una frase.

## Un obrador
Una panadería hace barras y hogazas. Cada barra lleva 200 g de harina y 5 minutos de trabajo; cada hogaza, 600 g y 10 minutos. Hay 60 kg de harina y 20 horas. Gana 0,40 € por barra y 1 € por hogaza.

| | Barra (x) | Hogaza (y) | Límite |
| Harina (kg) | 0,2 | 0,6 | 60 |
| Tiempo (min) | 5 | 10 | 1200 |

Simplifico: x + 3y ≤ 300; x + 2y ≤ 240.

!fn 0 320 0 140 80 20 (300-x)/3@0:300 (240-x)/2@0:240 .A,0,100 .B,120,60 | La región está debajo de las dos rectas a la vez.

::: ¿Qué conviene fabricar?
? F(x, y) = 0,4x + y en los vértices
F(0, 0) = 0
F(0, 100) = 100
F(120, 60) = 48 + 60 = 108
F(240, 0) = 96
= 120 barras y 60 hogazas: 108 €
:::

Observa las unidades: gramos con kilos y minutos con horas. Pásalo **todo** a lo mismo al hacer la tabla.

## ¿Qué lado sombreo?
Prueba con (0, 0). 0 + 0 ≤ 300: cierto, así que el lado del origen. Si la recta pasa por el origen, usa otro punto, como (10, 0).

«Al menos el doble de barras que de hogazas»: x ≥ 2y. Compruébalo con 10 barras y 3 hogazas, que lo cumple. Muchos escriben 2x ≥ y.

## Los vértices no se miden, se calculan
El dibujo orienta; las coordenadas salen de un **sistema**. x + 3y = 300 y x + 2y = 240: resto, y = 60, x = 120. Y descarta los cortes que quedan fuera de la región.

## Por qué en un vértice
Imagina la recta 0,4x + y = k moviéndose hacia arriba. Todas son paralelas. El último punto de la región que toca es una **esquina**. Si la recta es paralela a un lado, toca el lado entero: hay infinitas soluciones, todas las del segmento.

## Regiones abiertas
Si la región no está cerrada, puede haber mínimo y no máximo. Pasa en los problemas de dietas: «al menos 30 mg de…». Comer infinito cumple, pero cuesta infinito.

## Enteros
Si el vértice es (12,5; 7) y son autobuses, redondear puede sacarte de la región o no dar el mejor valor. Prueba los puntos **enteros** cercanos que cumplan todas las restricciones.

## Optimiza tu semana
x = horas de estudio, y = horas de deporte. Pon tus restricciones reales: total de horas libres, un mínimo de cada cosa, estudio al menos el doble… Inventa una función de «satisfacción», por ejemplo F = 3x + 5y. Dibuja la región y busca el óptimo. ¿Te gusta el resultado? Si no, ¿qué **restricción** se te había olvidado?
