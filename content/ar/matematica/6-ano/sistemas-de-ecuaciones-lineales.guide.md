## Discutir antes de resolver
A veces la pregunta no es «¿cuánto vale x?» sino «¿hay solución?, ¿cuántas?, ¿de qué depende?». Un ingeniero que diseña una red de tránsito quiere saber si los datos son *coherentes* antes de poner a trabajar a la computadora.

## Rouché en palabras
Comparás dos rangos: el de los coeficientes, A, y el de la ampliada, A*, que incluye la columna de resultados.

| Rangos | Cantidad de soluciones |
| iguales, y tantos como incógnitas | una |
| iguales, pero menos que las incógnitas | infinitas |
| distintos | ninguna |

Que rango(A*) sea mayor quiere decir que la columna de resultados pide algo que las ecuaciones no pueden dar.

## Con un parámetro
::: Discutir según k
? x + y + z = 1; x + ky + z = k; x + y + kz = 1
|A| = (k − 1)². Si k no es 1: una sola solución.
Con k = 1, las tres ecuaciones dicen x + y + z = 1.
Rangos 1 y 1, con 3 incógnitas
= k ≠ 1, determinado; k = 1, infinitas soluciones con dos parámetros
:::

El esquema es siempre el mismo: 1) |A| = 0; 2) para los demás valores, solución única; 3) cada valor especial **por separado**, volviendo a escribir el sistema. Concluir «si |A| = 0 no hay solución» es apresurado: puede haber infinitas. <!--wrong-->

## Cramer
2x + 3y = 8; x − y = −1. |A| = −5. Para x, cambio la primera columna por los resultados: −8 + 3 = −5. x = 1. Para y, la segunda: −2 − 8 = −10. y = 2.

Es elegante, pero para 4 o más incógnitas Gauss es muchísimo más rápido. Los programas usan Gauss.

## Homogéneos
Si todos los resultados son 0, siempre está la solución (0; 0; 0). La pregunta interesante es si hay **otras**: solo cuando |A| = 0.

## Geometría de tres planos
!flow una_solución: un_punto ; infinitas: una_recta_o_un_plano ; ninguna: sin_punto_común | Lo que forman tres planos según el tipo de sistema

Tres planos pueden cortarse de a dos y no tener nada en común los tres, como las caras de una carpa. El álgebra lo detecta con 0 = 5. <!--wrong-->

## Dar todas las soluciones
Con infinitas, elegí parámetro y expresá las demás. x + 2y − z = 3 e y + z = 1: con z = λ, y = 1 − λ, x = 1 + 3λ. Verificá con λ = 0: (1; 1; 0).

## Balancear ecuaciones químicas
a C₃H₈ + b O₂ → c CO₂ + d H₂O. Carbono: 3a = c. Hidrógeno: 8a = 2d. Oxígeno: 2b = 2c + d. Tres ecuaciones, cuatro incógnitas: infinitas soluciones. Con a = 1: c = 3, d = 4, b = 5. ¿Por qué tiene que haber infinitas? Porque duplicar todas las cantidades también es correcto. Balanceá con este método tres reacciones de tu libro de química, incluida una que te haya dado trabajo a ojo.
