## Helados y ahogados
En los meses en que se venden más helados, hay más personas que se ahogan. La correlación es alta y positiva. ¿Prohibimos los helados? Claro que no. Hay un tercer factor, el **calor**, que empuja a las dos variables. Correlación no es causa.

## Una nube con forma
| Horas de sueño | 5 | 6 | 7 | 8 | 9 |
| Errores en un test | 14 | 11 | 9 | 6 | 5 |

!xy 15 3 5,14 6,11 7,9 8,6 9,5 | A más sueño, menos errores: correlación negativa

La nube cuenta cuatro cosas: si hay relación, si es **positiva o negativa**, si es **fuerte o débil**, y si es recta o curva. Dibujala siempre antes de calcular.

## Qué dice r
- Entre −1 y 1.
- El **signo** da el sentido; el **tamaño** sin signo, la fuerza.
- r = −0,95 es una relación mucho más fuerte que r = 0,4. Que sea negativa no la hace débil. <!--wrong-->
- r cerca de 0 significa «no hay relación *lineal*». Los puntos de una parábola perfecta pueden dar r = 0.

En la tabla de arriba, r ≈ −0,99.

## La recta que mejor acompaña
La recta de regresión hace mínima la suma de los cuadrados de las distancias verticales. Siempre pasa por (x̄; ȳ), el centro de la nube: aquí (7; 9).

::: Estimar
? La recta es y = −2,3x + 25,1. ¿Errores con 7,5 horas? ¿Y con 14?
−2,3 · 7,5 + 25,1 = 7,85
−2,3 · 14 + 25,1 = −7,1
= casi 8; el segundo no tiene sentido
:::

Dentro del rango de los datos (*interpolar*) es razonable. Afuera (*extrapolar*), puede dar disparates, como cantidad negativa de errores.

La pendiente se interpreta: por cada hora más de sueño, unos 2,3 errores menos.

## Un punto cambia todo
Agregá a la nube un estudiante que durmió 9 horas y cometió 20 errores. r baja muchísimo y la recta se inclina. Los puntos alejados pesan. Preguntate por qué ese dato es distinto antes de decidir qué hacer.

## Tablas de doble entrada
Cuando las variables son categorías (barrio y medio de transporte) no hay r ni recta. Se compara con **porcentajes por fila**. Comparar cantidades sueltas engaña si los grupos tienen distinto tamaño.

## ¿Cómo se prueba una causa?
Con experimentos: se divide al azar a la gente en dos grupos y se cambia una sola cosa. Si no se puede experimentar, se necesitan muchos estudios distintos que apunten al mismo lado y una explicación de *cómo* actúa.

## Medir y sospechar
Medí altura y largo del pie de 15 personas. Hacé la nube, trazá a ojo la mejor recta y después calculala con una planilla. ¿Cuánto mediría alguien que dejó una huella de 27 cm? Los investigadores forenses usan esta idea. Buscá además un titular del tipo «Quienes toman X viven más» y proponé tres explicaciones alternativas.
