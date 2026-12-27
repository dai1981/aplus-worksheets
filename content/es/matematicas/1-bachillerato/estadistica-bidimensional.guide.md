## De la nube al número
La nube te dice *si* hay relación. La covarianza, en qué **sentido**. La correlación, con qué **fuerza**. La recta, *cuánto*.

## Covarianza con cuadrantes
Traza por (x̄, ȳ) dos ejes. Los puntos arriba-derecha y abajo-izquierda suman en positivo; los otros dos, en negativo. Si ganan los primeros, σₓᵧ > 0.

!draw 340 180 ; ~ 170,15 170,165 K 2 ; ~ 40,90 300,90 K 2 ; o 80 140 5 B ; o 110 120 5 B ; o 140 125 5 B ; o 150 78 5 R ; o 195 70 5 B ; o 205 102 5 R ; o 230 55 5 B ; o 265 35 5 B ; t 285 25 "+" 20 B ; t 55 158 "+" 20 B ; t 55 30 "−" 20 R ; t 285 155 "−" 20 R | Seis puntos en las zonas positivas y dos en las negativas: relación directa.

Su valor depende de las unidades: en centímetros es 100 veces mayor que en metros. Por eso, para comparar, se divide entre σₓ · σᵧ.

## Un cálculo completo
::: Horas de estudio (x) y nota (y): (1, 3), (2, 5), (3, 5), (4, 7), (5, 10)
? Hago columnas de x², y² y xy.
Σx = 15, Σy = 30 → x̄ = 3, ȳ = 6
Σx² = 55 → σₓ² = 11 − 9 = 2
Σy² = 208 → σᵧ² = 41,6 − 36 = 5,6
Σxy = 106 → σₓᵧ = 21,2 − 18 = 3,2
r = 3,2 : √(2 · 5,6) ≈ 0,956
= Correlación directa y muy fuerte
:::

Recta: pendiente 3,2 : 2 = 1,6. y − 6 = 1,6(x − 3) → y = 1,6x + 1,2.

Para no equivocarte: la varianza es «media de los cuadrados **menos** cuadrado de la media», y la covarianza, «media de los productos menos producto de las medias».

## Interpretar
- Pendiente 1,6: por cada hora más, 1,6 puntos más, *de media*.
- Con 3,5 h: 6,8. Fiable, está dentro del rango.
- Con 9 h: 15,6. Una nota imposible. La recta **no** vale fuera de los datos.

## r²: cuánto explica
r = 0,956 → r² ≈ 0,91. El 91 % de la variación de las notas se explica con la recta; el resto, por otras causas. Con r = 0,5, solo el 25 %. Un r de 0,5 suena a «la mitad», pero no lo es.

## Dos rectas
La recta de y sobre x sirve para estimar **y**. Si quieres estimar x a partir de y, hay otra, con pendiente σₓᵧ : σᵧ². Despejar x en la primera no da la segunda. Las dos se cortan en (x̄, ȳ), y cuanto mejor es la correlación, más se parecen.

## Marginales y condicionadas
En una tabla de doble entrada, los totales forman las distribuciones **marginales**. Cada fila por separado, una *condicionada*. Si todas las filas tienen los mismos porcentajes, las variables son independientes.

## Paradoja de Simpson
| | Fáciles | Difíciles | Total |
| Hospital A | 95 de 100 | 540 de 900 | 635 de 1000 |
| Hospital B | 810 de 900 | 50 de 100 | 860 de 1000 |

A cura mejor los casos fáciles (95 % contra 90 %) **y** los difíciles (60 % contra 50 %). Pero en total B parece mejor: 86 % contra 63,5 %. ¿Por qué? A recibe casi todos los difíciles. Una variable escondida puede dar la vuelta a una conclusión. (Datos inventados.)

## Con datos abiertos
Descarga del INE dos variables por provincias (por ejemplo, edad media y tasa de natalidad). Haz la nube en una hoja de cálculo, calcula r con la función de correlación y añade la recta con su r². Quita la provincia más alejada y repite. Redacta un informe de una página: qué se ve, qué **no** se puede concluir y qué tercera variable mirarías.
