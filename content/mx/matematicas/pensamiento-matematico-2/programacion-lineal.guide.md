## Pasteles con lo que hay
Una repostería hace pasteles de vainilla (x) y de chocolate (y). Hoy tiene harina, azúcar y mantequilla limitadas:

| | Vainilla | Chocolate | Hay |
| Harina (tazas) | 2 | 2 | 20 |
| Azúcar (tazas) | 1 | 2 | 16 |
| Mantequilla (barras) | 2 | 1 | 18 |
| Ganancia | $90 | $120 | |

¿Conviene hacer solo chocolate, que deja más? Con el azúcar alcanza para 8: $960. Veamos si se puede mejorar.

## De la tabla al plano
2x + 2y ≤ 20; x + 2y ≤ 16; 2x + y ≤ 18; x ≥ 0; y ≥ 0.

!fn 0 11 0 11 1 1 10-x@0:10 (16-x)/2@0:11 18-2*x@3.5:9 .A,0,8 .B,4,6 .C,8,2 .D,9,0 | La región factible es O, A, B, C, D: abajo de las tres rectas

Cada recta se dibuja con sus cortes. Para saber qué lado va, prueba el (0, 0): 0 ≤ 20, cumple; ese lado.

## Los vértices, calculados
- A(0, 8): azúcar con el eje.
- B: x + y = 10 con x + 2y = 16 → y = 6, x = 4.
- C: x + y = 10 con 2x + y = 18 → x = 8, y = 2.
- D(9, 0).

| Vértice | Ganancia 90x + 120y |
| (0, 0) | 0 |
| (0, 8) | 960 |
| (4, 6) | **1 080** |
| (8, 2) | 960 |
| (9, 0) | 810 |

Cuatro de vainilla y seis de chocolate. El dibujo ayuda, pero las coordenadas exactas se obtienen **resolviendo el sistema**, no a ojo.

## ¿Por qué en una esquina?
Dibuja 90x + 120y = 480: todas las parejas que ganan $480. Es una recta. Para ganar más, deslízala sin inclinarla. El último contacto con la región ocurre en una esquina, o en un lado completo si es paralela a él. Nunca solo en el interior.

::: ¿Y si cambia el precio?
? La ganancia de vainilla sube a $120, igual que la de chocolate.
F = 120x + 120y: en (4, 6) y (8, 2) da 1 200.
La recta de ganancia es paralela a x + y = 10.
= Todo el lado BC es óptimo: también (5, 5), (6, 4) y (7, 3)
:::

## Lo que sobra y lo que aprieta
En (4, 6): harina 20 de 20; azúcar 16 de 16; mantequilla 14 de 18. Sobran 4 barras. Comprar más mantequilla no ayuda. Conseguir más harina o azúcar **sí**. Ese análisis vale tanto como la respuesta.

## Minimizar
Para dietas o costos las restricciones suelen ser “al menos”. La región queda **abierta** hacia arriba; hay mínimo, pero quizá no haya máximo. Se evalúan los vértices igual.

## Frases que confunden
| Dice | Escribe |
| a lo más 12 | ≤ 12 |
| no menos de 5 | ≥ 5 |
| por lo menos el doble de y que de x | y ≥ 2x |
| el total no debe pasar de 30 | x + y ≤ 30 |

## Si deben ser enteros
¿Y si el vértice fuera (3.5, 4.8)? Redondear a (4, 5) podría salirse de la región. Hay que revisar los puntos enteros de **adentro** cercanos al vértice.

## De la guerra a los mercados
El método se desarrolló en el siglo XX para repartir recursos escasos. Hoy se usa con miles de variables: rutas, horarios de aviones, mezclas de alimento. La computadora recorre vértices, como tú.

## Tu negocio de fin de cursos
Elijan dos productos que venderían en una kermés. Investiguen receta, costo y precio de cada uno; anoten tres recursos limitados (dinero, tiempo, un ingrediente). Planteen, dibujen en GeoGebra, hallen vértices y decidan. Después cambien un dato, por ejemplo el doble de tiempo, y expliquen si mueve el óptimo. Presenten la recomendación en media cuartilla, como para alguien que no sabe álgebra.
